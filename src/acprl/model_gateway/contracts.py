"""Data exchanged with the model gateway."""

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from acprl.model_gateway.errors import TokenBudgetExceeded


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant", "tool"]
    content: str


class ToolSpec(BaseModel):
    name: str
    description: str
    parameters: dict[str, Any]


class ToolCall(BaseModel):
    name: str
    arguments: dict[str, Any]


class ModelInfo(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: str
    digest: str
    size_gb: float
    family: str
    parameter_size: str
    quantization: str
    capabilities: tuple[str, ...] = ()


class LoadedModel(BaseModel):
    name: str
    size_gb: float
    gpu_gb: float
    context_length: int


class ChatResult(BaseModel):
    content: str
    thinking: str
    tool_calls: list[ToolCall]
    done_reason: str
    prompt_tokens: int
    output_tokens: int
    load_s: float
    prompt_s: float
    generation_s: float
    wall_s: float


class TokenBudget(BaseModel):
    """A hard ceiling on tokens. Checked before each request and charged after it."""

    limit: int = Field(gt=0)
    used: int = 0

    @property
    def remaining(self) -> int:
        return max(self.limit - self.used, 0)

    def require_available(self) -> None:
        if self.remaining == 0:
            raise TokenBudgetExceeded(f"token budget of {self.limit} is exhausted")

    def charge(self, tokens: int) -> None:
        self.used += tokens
