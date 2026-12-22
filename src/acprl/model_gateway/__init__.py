"""The single shared path to local inference. Agents never talk to Ollama directly."""

from acprl.model_gateway.contracts import (
    ChatMessage,
    ChatResult,
    ModelInfo,
    TokenBudget,
    ToolCall,
    ToolSpec,
)
from acprl.model_gateway.errors import (
    CircuitOpenError,
    GatewayError,
    GatewayTimeoutError,
    ModelMismatchError,
    ModelNotFoundError,
    StructuredOutputError,
    TokenBudgetExceeded,
    TransientGatewayError,
)
from acprl.model_gateway.gateway import OllamaGateway

__all__ = [
    "ChatMessage",
    "ChatResult",
    "CircuitOpenError",
    "GatewayError",
    "GatewayTimeoutError",
    "ModelInfo",
    "ModelMismatchError",
    "ModelNotFoundError",
    "OllamaGateway",
    "StructuredOutputError",
    "TokenBudget",
    "TokenBudgetExceeded",
    "ToolCall",
    "ToolSpec",
    "TransientGatewayError",
]
