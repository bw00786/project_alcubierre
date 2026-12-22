"""Externally configurable settings, read from the environment and an optional ``.env`` file."""

from functools import lru_cache
from ipaddress import ip_address
from pathlib import Path
from typing import Annotated, Literal
from urllib.parse import urlsplit

from pydantic import AfterValidator, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[2]


def require_loopback(url: str) -> str:
    """Reject URLs that do not point at this machine (work order sections 5.1 and 29)."""
    host = urlsplit(url).hostname or ""
    try:
        loopback = ip_address(host).is_loopback
    except ValueError:
        loopback = host == "localhost"
    if not loopback:
        raise ValueError(f"service host must be loopback, got {host!r}")
    return url


def _require_loopback_secret(url: SecretStr) -> SecretStr:
    require_loopback(url.get_secret_value())
    return url


LoopbackUrl = Annotated[str, AfterValidator(require_loopback)]
LoopbackSecretUrl = Annotated[SecretStr, AfterValidator(_require_loopback_secret)]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=REPO_ROOT / ".env",
        env_ignore_empty=True,
        extra="ignore",
        frozen=True,
        hide_input_in_errors=True,  # URLs can contain passwords
    )

    ollama_base_url: LoopbackUrl = "http://localhost:11434"
    ollama_model: str = "qwen3.8:latest"
    ollama_model_digest: str | None = None
    ollama_num_ctx: int = Field(default=16384, ge=512)
    max_concurrent_llm_requests: int = Field(default=1, ge=1)
    llm_timeout_s: float = Field(default=900.0, gt=0)
    llm_max_retries: int = Field(default=2, ge=0, le=5)
    llm_keep_alive: str = "5m"

    database_url: LoopbackSecretUrl = SecretStr(
        "postgresql://acprl:acprl-local@localhost:55434/acprl"
    )
    redis_url: LoopbackSecretUrl = SecretStr("redis://localhost:56379/0")

    resource_limits_file: Path = REPO_ROOT / "config/resource_limits/default.toml"

    trace_exporter: Literal["none", "file", "otlp"] = "file"
    otlp_endpoint: LoopbackUrl = "http://localhost:4318/v1/traces"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    var_dir: Path = REPO_ROOT / "var"
    artifact_dir: Path = REPO_ROOT / "artifacts"


@lru_cache
def get_settings() -> Settings:
    return Settings()
