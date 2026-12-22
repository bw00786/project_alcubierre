from datetime import UTC, datetime

import pytest

from acprl.config import Settings
from acprl.resources.monitor import ResourceSnapshot
from acprl.resources.policy import MemoryLimits, ProtectionLimits, ResourceLimits


@pytest.fixture
def settings(tmp_path, monkeypatch) -> Settings:
    for name in Settings.model_fields:
        monkeypatch.delenv(name.upper(), raising=False)
    return Settings(
        _env_file=None,
        ollama_model="qwen-test:27b",
        trace_exporter="none",
        var_dir=tmp_path / "var",
        artifact_dir=tmp_path / "artifacts",
    )


@pytest.fixture
def limits() -> ResourceLimits:
    return ResourceLimits(
        memory=MemoryLimits(reserved_headroom_gb=3, inference_overhead_gb=1),
        protection=ProtectionLimits(
            min_available_memory_gb=2, min_free_disk_gb=50, max_memory_pressure_level=2
        ),
    )


@pytest.fixture
def make_snapshot():
    def make(**overrides) -> ResourceSnapshot:
        values = {
            "taken_at": datetime.now(UTC),
            "memory_total_gb": 48,
            "memory_available_gb": 30,
            "swap_used_gb": 0,
            "memory_pressure_level": 1,
            "cpu_percent": 5,
            "disk_free_gb": 500,
            "thermal_warning": False,
        }
        return ResourceSnapshot(**(values | overrides))

    return make
