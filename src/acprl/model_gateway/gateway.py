"""Ollama client shared by every agent."""

import asyncio
import time
from collections.abc import Callable, Sequence
from types import TracebackType
from typing import Any, Self

import httpx
import structlog
from pydantic import BaseModel, ValidationError

from acprl.config import Settings
from acprl.model_gateway.circuit import CircuitBreaker
from acprl.model_gateway.contracts import (
    ChatMessage,
    ChatResult,
    LoadedModel,
    ModelInfo,
    TokenBudget,
    ToolCall,
    ToolSpec,
)
from acprl.model_gateway.errors import (
    GatewayError,
    GatewayTimeoutError,
    ModelMismatchError,
    ModelNotFoundError,
    StructuredOutputError,
    TransientGatewayError,
)
from acprl.observability import metrics
from acprl.observability.tracing import research_span, set_attributes
from acprl.resources.monitor import GB, ResourceSnapshot, take_snapshot
from acprl.resources.policy import (
    ResourceLimitExceeded,
    ResourceLimits,
    admission_reasons,
    model_memory_gb,
)

log = structlog.get_logger(__name__)


class OllamaGateway:
    """Serialises access to one local model and enforces retries, budgets and memory limits."""

    def __init__(
        self,
        settings: Settings,
        *,
        transport: httpx.AsyncBaseTransport | None = None,
        snapshot: Callable[[], ResourceSnapshot] = take_snapshot,
        limits: ResourceLimits | None = None,
        enforce_memory_limits: bool = True,
        backoff_s: float = 1.0,
    ) -> None:
        self._settings = settings
        self._snapshot = snapshot
        self._limits = limits or ResourceLimits.load(settings.resource_limits_file)
        self._enforce_memory_limits = enforce_memory_limits
        self._backoff_s = backoff_s
        self._slots = asyncio.Semaphore(settings.max_concurrent_llm_requests)
        self._circuit = CircuitBreaker()
        self._model: ModelInfo | None = None
        self._http = httpx.AsyncClient(
            base_url=settings.ollama_base_url,
            timeout=httpx.Timeout(settings.llm_timeout_s, connect=5.0),
            transport=transport,
            trust_env=False,
        )

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await self._http.aclose()

    async def server_version(self) -> str:
        return str((await self._request("GET", "/api/version"))["version"])

    async def resolve_model(self) -> ModelInfo:
        """Find the configured model and check it against the pinned digest, if there is one."""
        if self._model is not None:
            return self._model
        wanted = self._settings.ollama_model
        if ":" not in wanted:
            wanted += ":latest"
        entries = (await self._request("GET", "/api/tags"))["models"]
        entry = next((item for item in entries if item["name"] == wanted), None)
        if entry is None:
            installed = ", ".join(sorted(item["name"] for item in entries)) or "none"
            raise ModelNotFoundError(f"model {wanted!r} is not installed (installed: {installed})")
        pinned = self._settings.ollama_model_digest
        if pinned and entry["digest"] != pinned:
            raise ModelMismatchError(
                f"model {wanted!r} has digest {entry['digest'][:12]}, expected {pinned[:12]}"
            )
        details = entry["details"]
        self._model = ModelInfo(
            name=entry["name"],
            digest=entry["digest"],
            size_gb=entry["size"] / GB,
            family=details["family"],
            parameter_size=details["parameter_size"],
            quantization=details["quantization_level"],
            capabilities=tuple(entry.get("capabilities") or ()),
        )
        return self._model

    async def loaded_model(self) -> LoadedModel | None:
        model = await self.resolve_model()
        for item in (await self._request("GET", "/api/ps"))["models"]:
            if item["name"] == model.name:
                return LoadedModel(
                    name=item["name"],
                    size_gb=item["size"] / GB,
                    gpu_gb=item["size_vram"] / GB,
                    context_length=item["context_length"],
                )
        return None

    async def unload(self) -> None:
        """Release the model's memory so scientific workloads can use it (Mode C)."""
        model = await self.resolve_model()
        await self._request("POST", "/api/generate", {"model": model.name, "keep_alive": 0})

    async def chat(
        self,
        messages: Sequence[ChatMessage],
        *,
        max_output_tokens: int,
        think: bool = False,
        tools: Sequence[ToolSpec] = (),
        response_schema: dict[str, Any] | None = None,
        temperature: float = 0.0,
        seed: int = 0,
        budget: TokenBudget | None = None,
        agent_id: str | None = None,
        prompt_version: str | None = None,
    ) -> ChatResult:
        model = await self.resolve_model()
        body: dict[str, Any] = {
            "model": model.name,
            "messages": [message.model_dump() for message in messages],
            "stream": False,
            "think": think,
            "keep_alive": self._settings.llm_keep_alive,
            "options": {
                "num_ctx": self._settings.ollama_num_ctx,
                "num_predict": max_output_tokens,
                "temperature": temperature,
                "seed": seed,
            },
        }
        if tools:
            body["tools"] = [{"type": "function", "function": tool.model_dump()} for tool in tools]
        if response_schema is not None:
            body["format"] = response_schema

        async with self._slots:
            if budget is not None:
                budget.require_available()
                body["options"]["num_predict"] = min(max_output_tokens, budget.remaining)
            with research_span(
                "llm.chat",
                model_identifier=model.name,
                agent_id=agent_id,
                prompt_version=prompt_version,
            ) as span:
                started = time.monotonic()
                try:
                    await self._require_memory(model)
                    payload = await self._request("POST", "/api/chat", body)
                except (GatewayError, ResourceLimitExceeded) as error:
                    metrics.LLM_REQUESTS.labels(model.name, type(error).__name__).inc()
                    log.warning("llm_request_failed", model=model.name, error=str(error))
                    raise
                result = _parse_chat(payload, time.monotonic() - started)
                tokens = result.prompt_tokens + result.output_tokens
                if budget is not None:
                    budget.charge(tokens)
                set_attributes(span, token_count=tokens, execution_duration=result.wall_s)
        metrics.LLM_REQUESTS.labels(model.name, "ok").inc()
        metrics.LLM_TOKENS.labels(model.name, "prompt").inc(result.prompt_tokens)
        metrics.LLM_TOKENS.labels(model.name, "output").inc(result.output_tokens)
        metrics.LLM_LATENCY.labels(model.name).observe(result.wall_s)
        return result

    async def structured[T: BaseModel](
        self,
        output_type: type[T],
        messages: Sequence[ChatMessage],
        *,
        max_output_tokens: int,
        repair_attempts: int = 1,
        think: bool = False,
        budget: TokenBudget | None = None,
        agent_id: str | None = None,
        prompt_version: str | None = None,
    ) -> T:
        """Return output validated as ``output_type``, or raise ``StructuredOutputError``.

        A response that fails validation is sent back with its errors at most
        ``repair_attempts`` times. Truncated responses are not repaired because the same
        output limit would truncate them again.
        """
        conversation = list(messages)
        attempt = 0
        while True:
            result = await self.chat(
                conversation,
                max_output_tokens=max_output_tokens,
                think=think,
                response_schema=output_type.model_json_schema(),
                budget=budget,
                agent_id=agent_id,
                prompt_version=prompt_version,
            )
            try:
                return output_type.model_validate_json(result.content)
            except ValidationError as error:
                metrics.STRUCTURED_OUTPUT_FAILURES.labels(self._settings.ollama_model).inc()
                if result.done_reason == "length":
                    raise StructuredOutputError(
                        f"{output_type.__name__} was truncated at {result.output_tokens} tokens"
                    ) from error
                if attempt >= repair_attempts:
                    raise StructuredOutputError(
                        f"{output_type.__name__} failed validation: {error}"
                    ) from error
                attempt += 1
                conversation += [
                    ChatMessage(role="assistant", content=result.content),
                    ChatMessage(
                        role="user",
                        content=f"That response is invalid. Return corrected JSON only.\n{error}",
                    ),
                ]

    async def _require_memory(self, model: ModelInfo) -> None:
        if not self._enforce_memory_limits or await self.loaded_model() is not None:
            return
        required = model_memory_gb(model.size_gb, self._limits)
        snapshot = await asyncio.to_thread(self._snapshot)
        reasons = admission_reasons(snapshot, self._limits, required)
        if reasons:
            raise ResourceLimitExceeded(f"refusing to load {model.name}: {'; '.join(reasons)}")

    async def _request(
        self, method: str, path: str, body: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        for attempt in range(self._settings.llm_max_retries + 1):
            self._circuit.require_closed()
            try:
                payload = await self._send(method, path, body)
            except TransientGatewayError as error:
                self._circuit.record_failure()
                if attempt == self._settings.llm_max_retries:
                    raise
                delay = self._backoff_s * 2**attempt
                log.warning("ollama_retry", path=path, attempt=attempt + 1, error=str(error))
                await asyncio.sleep(delay)
            else:
                self._circuit.record_success()
                return payload
        raise AssertionError("unreachable")

    async def _send(self, method: str, path: str, body: dict[str, Any] | None) -> dict[str, Any]:
        try:
            response = await self._http.request(method, path, json=body)
        except (httpx.ReadTimeout, httpx.WriteTimeout) as error:
            raise GatewayTimeoutError(f"Ollama timed out on {path}") from error
        except httpx.TransportError as error:
            raise TransientGatewayError(f"Ollama is unreachable on {path}: {error!r}") from error
        if response.status_code >= 500:
            raise TransientGatewayError(f"Ollama returned {response.status_code} on {path}")
        if response.is_error:
            raise GatewayError(
                f"Ollama rejected {path} with {response.status_code}: {response.text[:300]}"
            )
        payload: dict[str, Any] = response.json()
        return payload


def _parse_chat(payload: dict[str, Any], wall_s: float) -> ChatResult:
    message = payload["message"]
    return ChatResult(
        content=message.get("content") or "",
        thinking=message.get("thinking") or "",
        tool_calls=[
            ToolCall(name=call["function"]["name"], arguments=call["function"]["arguments"])
            for call in message.get("tool_calls") or []
        ],
        done_reason=payload.get("done_reason", ""),
        prompt_tokens=payload.get("prompt_eval_count", 0),
        output_tokens=payload.get("eval_count", 0),
        load_s=payload.get("load_duration", 0) / 1e9,
        prompt_s=payload.get("prompt_eval_duration", 0) / 1e9,
        generation_s=payload.get("eval_duration", 0) / 1e9,
        wall_s=wall_s,
    )
