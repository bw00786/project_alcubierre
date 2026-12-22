import pytest

from acprl.config import Settings
from acprl.resources.monitor import parse_thermal
from acprl.resources.policy import ResourceLimits, admission_reasons


@pytest.mark.parametrize(
    ("host", "expected"),
    [
        ({"memory_available_gb": 1.5}, "available memory"),
        ({"memory_pressure_level": 4}, "critical"),
        ({"disk_free_gb": 10}, "free disk"),
        ({"thermal_warning": True}, "thermal"),
    ],
)
def test_protection_blocks_even_tiny_workloads(limits, make_snapshot, host, expected):
    assert expected in admission_reasons(make_snapshot(**host), limits, required_gb=0)[0]


def test_headroom_is_reserved(limits, make_snapshot):
    assert admission_reasons(make_snapshot(memory_available_gb=21), limits, 18) == []
    assert admission_reasons(make_snapshot(memory_available_gb=20.9), limits, 18)


def test_unobservable_measurements_do_not_block(limits, make_snapshot):
    snapshot = make_snapshot(memory_pressure_level=None, thermal_warning=None)
    assert admission_reasons(snapshot, limits, 1) == []


def test_committed_limits_are_valid_and_typos_are_rejected(tmp_path):
    path = Settings(_env_file=None).resource_limits_file
    assert ResourceLimits.load(path).memory.reserved_headroom_gb > 0
    broken = tmp_path / "limits.toml"
    broken.write_text(path.read_text().replace("min_free_disk_gb", "min_free_disc_gb"))
    with pytest.raises(ValueError, match="min_free_disc_gb"):
        ResourceLimits.load(broken)


@pytest.mark.parametrize(
    ("output", "expected"),
    [
        ("Note: No thermal warning level has been recorded", False),
        ("CPU_Scheduler_Limit = 100\nCPU_Speed_Limit = 70", True),
        ("CPU_Speed_Limit = 100", False),
        ("something new", None),
        (None, None),
    ],
)
def test_thermal_state_is_unknown_unless_recognised(output, expected):
    assert parse_thermal(output) is expected
