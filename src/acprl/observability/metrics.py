"""Prometheus metrics. The HTTP endpoint that exposes them arrives with the API in Phase 1."""

from prometheus_client import Counter, Histogram

LLM_REQUESTS = Counter("acprl_llm_requests_total", "LLM requests by outcome", ["model", "outcome"])
LLM_TOKENS = Counter("acprl_llm_tokens_total", "LLM tokens by direction", ["model", "direction"])
LLM_LATENCY = Histogram(
    "acprl_llm_request_seconds",
    "LLM request wall time",
    ["model"],
    buckets=(1, 2.5, 5, 10, 20, 40, 80, 160, 320, 640),
)
STRUCTURED_OUTPUT_FAILURES = Counter(
    "acprl_structured_output_failures_total", "Responses that failed schema validation", ["model"]
)
