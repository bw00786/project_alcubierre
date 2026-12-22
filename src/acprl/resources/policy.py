"""Deterministic admission control. Stability takes priority over utilisation (section 26.3)."""

import tomllib
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

from acprl.resources.monitor import ResourceSnapshot


class ResourceLimitExceeded(RuntimeError):
    """The workload was refused because it would breach an approved resource limit."""


class _Limits(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class MemoryLimits(_Limits):
    reserved_headroom_gb: float = Field(ge=0)
    inference_overhead_gb: float = Field(ge=0)


class ProtectionLimits(_Limits):
    min_available_memory_gb: float = Field(ge=0)
    min_free_disk_gb: float = Field(ge=0)
    max_memory_pressure_level: int = Field(ge=1, le=4)


class ResourceLimits(_Limits):
    memory: MemoryLimits
    protection: ProtectionLimits

    @classmethod
    def load(cls, path: Path) -> "ResourceLimits":
        return cls.model_validate(tomllib.loads(path.read_text()))


def protection_reasons(snapshot: ResourceSnapshot, limits: ResourceLimits) -> list[str]:
    """Return why the laboratory must be in Mode D; an empty list means it need not be."""
    protection = limits.protection
    reasons = []
    if snapshot.memory_available_gb < protection.min_available_memory_gb:
        reasons.append(
            f"available memory {snapshot.memory_available_gb:.1f} GB is below "
            f"{protection.min_available_memory_gb:.1f} GB"
        )
    level = snapshot.memory_pressure_level
    if level is not None and level > protection.max_memory_pressure_level:
        reasons.append(f"memory pressure level {level} is critical")
    if snapshot.disk_free_gb < protection.min_free_disk_gb:
        reasons.append(
            f"free disk {snapshot.disk_free_gb:.0f} GB is below "
            f"{protection.min_free_disk_gb:.0f} GB"
        )
    if snapshot.thermal_warning:
        reasons.append("macOS reports thermal throttling")
    return reasons


def admission_reasons(
    snapshot: ResourceSnapshot, limits: ResourceLimits, required_gb: float
) -> list[str]:
    """Return why a workload needing ``required_gb`` must be refused; empty means admitted."""
    reasons = protection_reasons(snapshot, limits)
    needed = required_gb + limits.memory.reserved_headroom_gb
    if snapshot.memory_available_gb < needed:
        reasons.append(
            f"workload needs {required_gb:.1f} GB plus {limits.memory.reserved_headroom_gb:.1f} GB "
            f"headroom but only {snapshot.memory_available_gb:.1f} GB is available"
        )
    return reasons


def model_memory_gb(file_size_gb: float, limits: ResourceLimits) -> float:
    return file_size_gb + limits.memory.inference_overhead_gb
