"""Point-in-time measurements of the host. Values macOS does not expose are reported as None."""

import re
import shutil
import subprocess
from datetime import UTC, datetime
from pathlib import Path

import psutil
from pydantic import BaseModel

GB = 1024**3


class ResourceSnapshot(BaseModel):
    taken_at: datetime
    memory_total_gb: float
    memory_available_gb: float
    swap_used_gb: float
    memory_pressure_level: int | None
    cpu_percent: float
    disk_free_gb: float
    thermal_warning: bool | None


def _run(*command: str) -> str | None:
    try:
        result = subprocess.run(  # noqa: S603 - fixed argument lists, no shell
            command, capture_output=True, text=True, timeout=10, check=True
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return result.stdout.strip()


def sysctl(name: str) -> str | None:
    return _run("/usr/sbin/sysctl", "-n", name)


def parse_thermal(pmset_output: str | None) -> bool | None:
    """Interpret ``pmset -g therm``; None means the state could not be observed."""
    if not pmset_output:
        return None
    limit = re.search(r"CPU_Speed_Limit\s*=\s*(\d+)", pmset_output)
    if limit:
        return int(limit.group(1)) < 100
    if "No thermal warning level has been recorded" in pmset_output:
        return False
    return None


def take_snapshot(disk_path: Path = Path("/")) -> ResourceSnapshot:
    memory = psutil.virtual_memory()
    pressure = sysctl("kern.memorystatus_vm_pressure_level")
    return ResourceSnapshot(
        taken_at=datetime.now(UTC),
        memory_total_gb=memory.total / GB,
        memory_available_gb=memory.available / GB,
        swap_used_gb=psutil.swap_memory().used / GB,
        memory_pressure_level=int(pressure) if pressure and pressure.isdigit() else None,
        cpu_percent=psutil.cpu_percent(interval=0.2),
        disk_free_gb=shutil.disk_usage(disk_path).free / GB,
        thermal_warning=parse_thermal(_run("/usr/bin/pmset", "-g", "therm")),
    )
