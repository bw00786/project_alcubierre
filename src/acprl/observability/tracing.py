"""OpenTelemetry setup and the trace attribute vocabulary from work order section 28."""

from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from pathlib import Path
from threading import Lock

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import ReadableSpan, TracerProvider
from opentelemetry.sdk.trace.export import (
    BatchSpanProcessor,
    SimpleSpanProcessor,
    SpanExporter,
    SpanExportResult,
)
from opentelemetry.trace import Span
from opentelemetry.util.types import AttributeValue

from acprl import __version__
from acprl.config import Settings

TRACE_ATTRIBUTES = frozenset(
    {
        "research_program_id",
        "campaign_id",
        "hypothesis_id",
        "experiment_id",
        "agent_id",
        "model_identifier",
        "prompt_version",
        "tool_name",
        "token_count",
        "execution_duration",
        "validation_status",
        "artifact_hash",
        "resource_consumption",
    }
)


class JsonlSpanExporter(SpanExporter):
    """Appends one JSON object per span, so tracing needs no running collector."""

    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self._path = path
        self._lock = Lock()

    def export(self, spans: Sequence[ReadableSpan]) -> SpanExportResult:
        try:
            with self._lock, self._path.open("a") as stream:
                stream.writelines(span.to_json(indent=None) + "\n" for span in spans)
        except OSError:
            return SpanExportResult.FAILURE
        return SpanExportResult.SUCCESS


def configure_tracing(settings: Settings) -> TracerProvider | None:
    """Install the configured exporter. Returns None when tracing is disabled."""
    if settings.trace_exporter == "none":
        return None
    provider = TracerProvider(
        resource=Resource.create({"service.name": "acprl", "service.version": __version__})
    )
    if settings.trace_exporter == "otlp":
        provider.add_span_processor(
            BatchSpanProcessor(OTLPSpanExporter(endpoint=settings.otlp_endpoint))
        )
    else:
        provider.add_span_processor(
            SimpleSpanProcessor(JsonlSpanExporter(settings.var_dir / "traces.jsonl"))
        )
    trace.set_tracer_provider(provider)
    return provider


def set_attributes(span: Span, **attributes: AttributeValue | None) -> None:
    unknown = attributes.keys() - TRACE_ATTRIBUTES
    if unknown:
        raise ValueError(f"unknown trace attributes: {sorted(unknown)}")
    for name, value in attributes.items():
        if value is not None:
            span.set_attribute(name, value)


@contextmanager
def research_span(name: str, **attributes: AttributeValue | None) -> Iterator[Span]:
    with trace.get_tracer("acprl").start_as_current_span(name) as span:
        set_attributes(span, **attributes)
        yield span
