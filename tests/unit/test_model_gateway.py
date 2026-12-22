import json

import httpx
import pytest
from pydantic import BaseModel, Field

from acprl.model_gateway import (
    ChatMessage,
    CircuitOpenError,
    GatewayError,
    GatewayTimeoutError,
    ModelMismatchError,
    ModelNotFoundError,
    OllamaGateway,
    StructuredOutputError,
    TokenBudget,
    TokenBudgetExceeded,
    TransientGatewayError,
)
from acprl.model_gateway.circuit import CircuitBreaker
from acprl.resources.monitor import GB
from acprl.resources.policy import ResourceLimitExceeded

USER = [ChatMessage(role="user", content="hi")]


class Answer(BaseModel):
    value: int = Field(gt=0)


class FakeOllama:
    """Serves the metadata endpoints; /api/chat replays scripted replies in order."""

    def __init__(self, *replies, loaded=True):
        self.replies = list(replies)
        self.loaded = loaded
        self.chats = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/tags":
            details = {
                "family": "qwen",
                "parameter_size": "27B",
                "quantization_level": "Q4_K_M",
            }
            entry = {
                "name": "qwen-test:27b",
                "digest": "abc",
                "size": 17 * GB,
                "details": details,
            }
            return httpx.Response(200, json={"models": [entry]})
        if request.url.path == "/api/ps":
            entry = {
                "name": "qwen-test:27b",
                "size": 1,
                "size_vram": 1,
                "context_length": 4096,
            }
            return httpx.Response(200, json={"models": [entry] if self.loaded else []})
        self.chats.append(json.loads(request.content))
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply


def reply(content="ok", done_reason="stop", prompt=10, output=5):
    return httpx.Response(
        200,
        json={
            "message": {"role": "assistant", "content": content},
            "done_reason": done_reason,
            "prompt_eval_count": prompt,
            "eval_count": output,
        },
    )


@pytest.fixture
def make_gateway(settings, limits, make_snapshot):
    def make(server, *, snapshot=None, **overrides):
        return OllamaGateway(
            settings.model_copy(update=overrides),
            transport=httpx.MockTransport(server),
            snapshot=lambda: snapshot or make_snapshot(),
            limits=limits,
            backoff_s=0,
        )

    return make


async def test_server_errors_and_lost_connections_are_retried(make_gateway):
    server = FakeOllama(httpx.Response(503), httpx.ConnectError("refused"), reply("done"))
    async with make_gateway(server) as gateway:
        assert (await gateway.chat(USER, max_output_tokens=10)).content == "done"
    assert len(server.chats) == 3


async def test_retries_are_bounded(make_gateway):
    server = FakeOllama(*[httpx.Response(500)] * 3)
    async with make_gateway(server) as gateway:
        with pytest.raises(TransientGatewayError):
            await gateway.chat(USER, max_output_tokens=10)
    assert server.replies == []


@pytest.mark.parametrize(
    ("failure", "error"),
    [
        (httpx.ReadTimeout("slow"), GatewayTimeoutError),
        (httpx.Response(400, text="bad request"), GatewayError),
    ],
)
async def test_non_transient_failures_are_not_retried(make_gateway, failure, error):
    server = FakeOllama(failure)
    async with make_gateway(server) as gateway:
        with pytest.raises(error) as caught:
            await gateway.chat(USER, max_output_tokens=10)
    assert not isinstance(caught.value, TransientGatewayError)
    assert len(server.chats) == 1


async def test_missing_model_names_the_installed_ones(make_gateway):
    async with make_gateway(FakeOllama(), ollama_model="absent:1b") as gateway:
        with pytest.raises(ModelNotFoundError, match="qwen-test:27b"):
            await gateway.chat(USER, max_output_tokens=10)


async def test_changed_weights_are_rejected(make_gateway):
    server = FakeOllama(reply())
    async with make_gateway(server, ollama_model_digest="def") as gateway:
        with pytest.raises(ModelMismatchError):
            await gateway.chat(USER, max_output_tokens=10)
    assert server.chats == []


async def test_model_is_not_loaded_without_enough_memory(make_gateway, make_snapshot):
    snapshot = make_snapshot(memory_available_gb=20)
    server = FakeOllama(reply(), loaded=False)
    async with make_gateway(server, snapshot=snapshot) as gateway:
        with pytest.raises(ResourceLimitExceeded, match=r"20\.0 GB is available"):
            await gateway.chat(USER, max_output_tokens=10)
    assert server.chats == []


async def test_loaded_model_is_not_charged_for_memory_twice(make_gateway, make_snapshot):
    snapshot = make_snapshot(memory_available_gb=4)
    async with make_gateway(FakeOllama(reply()), snapshot=snapshot) as gateway:
        await gateway.chat(USER, max_output_tokens=10)


async def test_budget_caps_output_and_then_blocks(make_gateway):
    server = FakeOllama(reply(prompt=10, output=20))
    budget = TokenBudget(limit=30)
    async with make_gateway(server) as gateway:
        await gateway.chat(USER, max_output_tokens=500, budget=budget)
        with pytest.raises(TokenBudgetExceeded):
            await gateway.chat(USER, max_output_tokens=500, budget=budget)
    assert [chat["options"]["num_predict"] for chat in server.chats] == [30]


async def test_invalid_structured_output_is_repaired_with_the_error(make_gateway):
    server = FakeOllama(reply('{"value": -1}'), reply('{"value": 7}'))
    async with make_gateway(server) as gateway:
        assert (await gateway.structured(Answer, USER, max_output_tokens=10)).value == 7
    assert "greater than 0" in server.chats[1]["messages"][-1]["content"]


async def test_structured_output_gives_up_after_the_repair_limit(make_gateway):
    server = FakeOllama(*[reply('{"value": -1}')] * 3)
    async with make_gateway(server) as gateway:
        with pytest.raises(StructuredOutputError):
            await gateway.structured(Answer, USER, max_output_tokens=10)
    assert len(server.chats) == 2


async def test_truncated_structured_output_is_not_retried(make_gateway):
    server = FakeOllama(reply('{"value":', done_reason="length"), reply('{"value": 7}'))
    async with make_gateway(server) as gateway:
        with pytest.raises(StructuredOutputError, match="truncated"):
            await gateway.structured(Answer, USER, max_output_tokens=10)
    assert len(server.chats) == 1


def test_circuit_opens_then_allows_a_trial_and_reopens_on_failure():
    now = 0.0
    circuit = CircuitBreaker(failure_threshold=2, cooldown_s=30, clock=lambda: now)
    circuit.record_failure()
    circuit.require_closed()
    circuit.record_failure()
    with pytest.raises(CircuitOpenError):
        circuit.require_closed()
    now = 31.0
    circuit.require_closed()
    circuit.record_failure()
    with pytest.raises(CircuitOpenError):
        circuit.require_closed()
    now = 62.0
    circuit.record_success()
    circuit.record_failure()
    circuit.require_closed()
