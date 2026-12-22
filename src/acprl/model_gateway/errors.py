"""Failure taxonomy. Only infrastructure faults are retryable (work order section 27.1)."""


class GatewayError(RuntimeError):
    """Base class for all model gateway failures."""


class TransientGatewayError(GatewayError):
    """Ollama was unreachable or returned a server error; the gateway retries these."""


class GatewayTimeoutError(GatewayError):
    """Generation exceeded its time limit. Not retried: the same request would time out again."""


class CircuitOpenError(GatewayError):
    """Ollama failed repeatedly, so requests are refused until the cool-down elapses."""


class ModelNotFoundError(GatewayError):
    """The configured model is not installed."""


class ModelMismatchError(GatewayError):
    """The installed model does not match the pinned digest."""


class TokenBudgetExceeded(GatewayError):
    """The caller has no tokens left."""


class StructuredOutputError(GatewayError):
    """The model did not produce output satisfying the required schema."""
