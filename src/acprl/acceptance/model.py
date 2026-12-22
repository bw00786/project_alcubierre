"""Benchmarks the configured local model.

Thresholds are fixed here rather than chosen after seeing results. Changing one changes an
acceptance policy, which needs human approval (work order section 25).
"""

import asyncio
import random
import re
import threading
import time
from typing import Annotated, Literal, Self

import structlog
from pydantic import BaseModel, Field, StringConstraints, model_validator

from acprl.acceptance.results import Check, Criterion, Status
from acprl.model_gateway import (
    ChatMessage,
    GatewayError,
    OllamaGateway,
    StructuredOutputError,
    ToolSpec,
)
from acprl.resources.monitor import ResourceSnapshot, take_snapshot

log = structlog.get_logger(__name__)

STRUCTURED_FIRST_ATTEMPT_MIN = 0.9
TOOL_ACCURACY_MIN = 0.8
REASONING_ACCURACY_MIN = 0.8
MAX_ACCEPTABLE_SWAP_GROWTH_GB = 1.0
REASONING_OUTPUT_TOKENS = 4096


class ParameterBound(BaseModel):
    name: Annotated[str, StringConstraints(pattern=r"^[a-zA-Z_][a-zA-Z0-9_]*$")]
    lower: float
    upper: float

    @model_validator(mode="after")
    def _ordered(self) -> Self:
        if self.lower >= self.upper:
            raise ValueError("lower must be less than upper")
        return self


class MetricFamilyProposal(BaseModel):
    """Shaped like an agent contract, including a rule that a JSON grammar cannot enforce."""

    name: str = Field(min_length=3, max_length=80)
    coordinates: list[str] = Field(min_length=4, max_length=4)
    signature: Literal["-+++", "+---"]
    parameters: list[ParameterBound] = Field(min_length=1, max_length=4)
    assumptions: list[str] = Field(min_length=1, max_length=5)
    hypothesis: str = Field(min_length=20, max_length=600)


STRUCTURED_TOPICS = (
    "a warp bubble with a thicker wall",
    "a warp bubble with an elliptical cross-section",
    "a warp shell with positive ADM mass",
    "a zero-expansion Natario-type shift vector",
    "a subluminal bubble with a smooth compact wall function",
    "a time-dependent bubble that accelerates from rest",
    "a cylindrically symmetric warp tube",
    "a bubble in a de Sitter background",
    "a lapse function that varies inside the bubble wall",
    "a superposition of two concentric bubble walls",
)

TOOLS = (
    ToolSpec(
        name="compute_ricci_scalar",
        description="Compute the Ricci scalar of a named metric.",
        parameters={
            "type": "object",
            "properties": {"metric": {"type": "string"}},
            "required": ["metric"],
        },
    ),
    ToolSpec(
        name="search_literature",
        description="Search indexed scientific publications by topic.",
        parameters={
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"],
        },
    ),
)

# (prompt, expected tool or None, text expected in the arguments)
TOOL_CASES: tuple[tuple[str, str | None, str], ...] = (
    (
        "What is the Ricci scalar of the Schwarzschild metric? Use a tool.",
        "compute_ricci_scalar",
        "schwarzschild",
    ),
    ("Compute the scalar curvature of the Kerr metric.", "compute_ricci_scalar", "kerr"),
    ("Find papers about quantum energy inequalities.", "search_literature", "quantum"),
    (
        "Which publications discuss horizons in warp drive spacetimes?",
        "search_literature",
        "horizon",
    ),
    ("Reply with the single word READY.", None, ""),
)

# Each answer follows from a textbook identity, given beside it.
REASONING_CASES: tuple[tuple[str, float], ...] = (
    # K = 48 M^2 / r^6
    (
        "In geometrised units, what is the Kretschmann scalar of the Schwarzschild metric with "
        "M = 1 at r = 2?",
        0.75,
    ),
    # R = 4 Lambda
    (
        "What is the Ricci scalar of four-dimensional de Sitter spacetime with cosmological "
        "constant Lambda = 3, using signature (-,+,+,+)?",
        12.0,
    ),
    # n^2 (n^2 - 1) / 12
    (
        "How many algebraically independent components does the Riemann tensor have in five "
        "dimensions?",
        50.0,
    ),
    # R + K^2 - K_ij K^ij = 16 pi rho
    (
        "In the 3+1 formalism a spatial slice is flat and K_ij = 2 gamma_ij in three spatial "
        "dimensions. By the Hamiltonian constraint, what is 16 pi rho?",
        24.0,
    ),
    # theta = v (x / r) df/dr
    (
        "For the Alcubierre metric the expansion of Eulerian observers is "
        "theta = v (x/r) df/dr. Evaluate it for v = 2, x = 3, r = 5, df/dr = -1.",
        -1.2,
    ),
)


class MemoryRecorder:
    """Samples the host in the background and keeps the worst values seen."""

    def __init__(self) -> None:
        self.baseline = take_snapshot()
        self.min_available_gb = self.baseline.memory_available_gb
        self.max_swap_gb = self.baseline.swap_used_gb
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._sample, daemon=True)

    def __enter__(self) -> Self:
        self._thread.start()
        return self

    def __exit__(self, *_: object) -> None:
        self._stop.set()
        self._thread.join()

    def _sample(self) -> None:
        while not self._stop.wait(0.5):
            self.record(take_snapshot())

    def record(self, snapshot: ResourceSnapshot) -> None:
        self.min_available_gb = min(self.min_available_gb, snapshot.memory_available_gb)
        self.max_swap_gb = max(self.max_swap_gb, snapshot.swap_used_gb)

    @property
    def swap_growth_gb(self) -> float:
        return self.max_swap_gb - self.baseline.swap_used_gb


async def check_model(gateway: OllamaGateway) -> list[Check]:
    """Run every model benchmark, then unload the model whatever happened."""
    checks: list[Check] = []
    try:
        model = await gateway.resolve_model()
        if await gateway.loaded_model() is not None:
            await gateway.unload()
            await asyncio.sleep(5)
        with MemoryRecorder() as memory:
            for benchmark in (_generation, _long_context, _structured, _tools, _reasoning):
                log.info("benchmark_started", benchmark=benchmark.__name__.strip("_"))
                checks.append(await benchmark(gateway))
            loaded = await gateway.loaded_model()
        checks.append(
            Check(
                name="model-memory",
                criterion=Criterion.MEMORY,
                status=(
                    Status.PASS
                    if memory.swap_growth_gb <= MAX_ACCEPTABLE_SWAP_GROWTH_GB
                    else Status.WARN
                ),
                detail="host memory sampled every 0.5 s for the whole benchmark",
                measurements={
                    "model": model.name,
                    "digest": model.digest,
                    "quantization": model.quantization,
                    "parameter_size": model.parameter_size,
                    "file_gb": round(model.size_gb, 2),
                    "loaded_gb": round(loaded.size_gb, 2) if loaded else None,
                    "gpu_gb": round(loaded.gpu_gb, 2) if loaded else None,
                    "context_length": loaded.context_length if loaded else None,
                    "available_before_gb": round(memory.baseline.memory_available_gb, 1),
                    "min_available_gb": round(memory.min_available_gb, 1),
                    "swap_before_gb": round(memory.baseline.swap_used_gb, 1),
                    "swap_growth_gb": round(memory.swap_growth_gb, 1),
                },
            )
        )
    except Exception as error:
        log.error("model_benchmark_failed", error=str(error))
        checks.append(
            Check(
                name="model-benchmark",
                criterion=Criterion.INFERENCE,
                status=Status.FAIL,
                detail=f"{type(error).__name__}: {error}",
            )
        )
        checks.append(
            Check(
                name="model-memory",
                criterion=Criterion.MEMORY,
                status=Status.NOT_EVALUATED,
                detail="the model benchmark did not finish",
            )
        )
    finally:
        try:
            await gateway.unload()
        except GatewayError as error:
            log.warning("model_unload_failed", error=str(error))
    return checks


async def _generation(gateway: OllamaGateway) -> Check:
    prompt = "Explain in about 250 words how the Einstein tensor is built from the metric."
    result = await gateway.chat([ChatMessage(role="user", content=prompt)], max_output_tokens=400)
    return Check(
        name="generation",
        criterion=Criterion.INFERENCE,
        status=Status.PASS if result.output_tokens > 50 else Status.FAIL,
        detail="cold start, then uncached generation without thinking",
        measurements={
            "load_s": round(result.load_s, 1),
            "output_tokens": result.output_tokens,
            "tokens_per_s": round(result.output_tokens / result.generation_s, 1),
        },
    )


async def _long_context(gateway: OllamaGateway) -> Check:
    rng = random.Random(0)  # noqa: S311 - reproducible filler, not security
    lines = [
        f"Run {index:04d}: grid {rng.choice([64, 128, 256])}, residual {rng.random():.6f}"
        for index in range(480)
    ]
    residual = re.search(r"residual (\S+)", lines[137])
    assert residual is not None  # noqa: S101 - guaranteed by the format above
    question = "What is the residual of run 0137? Reply with the number only."
    result = await gateway.chat(
        [ChatMessage(role="user", content="\n".join([*lines, question]))], max_output_tokens=30
    )
    found = residual.group(1) in result.content
    return Check(
        name="long-context",
        criterion=Criterion.INFERENCE,
        status=Status.PASS if found else Status.FAIL,
        detail="retrieved" if found else f"expected {residual.group(1)}, got {result.content!r}",
        measurements={
            "prompt_tokens": result.prompt_tokens,
            "prompt_tokens_per_s": round(result.prompt_tokens / result.prompt_s, 1),
            "prompt_s": round(result.prompt_s, 1),
        },
    )


async def _structured(gateway: OllamaGateway) -> Check:
    valid, failures, started = 0, [], time.monotonic()
    for topic in STRUCTURED_TOPICS:
        prompt = (
            f"Propose a parameterised spacetime metric family for {topic}. "
            "Give at most three parameters with numeric bounds. Keep every text field short."
        )
        try:
            await gateway.structured(
                MetricFamilyProposal,
                [ChatMessage(role="user", content=prompt)],
                max_output_tokens=800,
                repair_attempts=0,
            )
            valid += 1
        except StructuredOutputError as error:
            failures.append(" ".join(str(error).split())[:200])
    rate = valid / len(STRUCTURED_TOPICS)
    return Check(
        name="structured-output",
        criterion=Criterion.STRUCTURED_OUTPUT,
        status=Status.PASS if rate >= STRUCTURED_FIRST_ATTEMPT_MIN else Status.FAIL,
        detail="; ".join(failures) or "every first response passed schema and semantic validation",
        measurements={
            "trials": len(STRUCTURED_TOPICS),
            "first_attempt_valid": valid,
            "required_rate": STRUCTURED_FIRST_ATTEMPT_MIN,
            "mean_s": round((time.monotonic() - started) / len(STRUCTURED_TOPICS), 1),
        },
    )


async def _tools(gateway: OllamaGateway) -> Check:
    correct, failures = 0, []
    for prompt, expected, argument in TOOL_CASES:
        result = await gateway.chat(
            [ChatMessage(role="user", content=prompt)], max_output_tokens=300, tools=TOOLS
        )
        calls = result.tool_calls
        if expected is None:
            passed = not calls
        else:
            passed = (
                len(calls) == 1
                and calls[0].name == expected
                and argument in str(calls[0].arguments).lower()
            )
        correct += passed
        if not passed:
            failures.append(f"{prompt!r} -> {[call.model_dump() for call in calls]}")
    return Check(
        name="tool-calling",
        criterion=Criterion.INFERENCE,
        status=Status.PASS if correct / len(TOOL_CASES) >= TOOL_ACCURACY_MIN else Status.WARN,
        detail="; ".join(failures) or "every case chose the right tool, or correctly chose none",
        measurements={"cases": len(TOOL_CASES), "correct": correct},
    )


def parse_answer(text: str) -> float | None:
    """Read the number after the last ``ANSWER:`` marker, allowing simple fractions."""
    matches = re.findall(r"ANSWER:\s*\**\s*(-?\d+(?:\.\d+)?)(?:\s*/\s*(\d+(?:\.\d+)?))?", text)
    if not matches:
        return None
    numerator, denominator = matches[-1]
    if not denominator:
        return float(numerator)
    return float(numerator) / float(denominator) if float(denominator) else None


async def _reasoning(gateway: OllamaGateway) -> Check:
    correct, failures, truncated, started = 0, [], 0, time.monotonic()
    for question, expected in REASONING_CASES:
        prompt = f"{question}\nEnd with one line: ANSWER: <number>"
        result = await gateway.chat(
            [ChatMessage(role="user", content=prompt)],
            max_output_tokens=REASONING_OUTPUT_TOKENS,
            think=True,
        )
        answer = parse_answer(result.content)
        truncated += result.done_reason == "length"
        if answer is not None and abs(answer - expected) < 1e-6:
            correct += 1
        else:
            failures.append(f"expected {expected}, got {answer}")
    accuracy = correct / len(REASONING_CASES)
    return Check(
        name="reasoning",
        criterion=Criterion.INFERENCE,
        status=Status.PASS if accuracy >= REASONING_ACCURACY_MIN else Status.WARN,
        detail="; ".join(failures) or "every answer matched the textbook value",
        measurements={
            "cases": len(REASONING_CASES),
            "correct": correct,
            "truncated": truncated,
            "mean_s": round((time.monotonic() - started) / len(REASONING_CASES), 1),
        },
    )
