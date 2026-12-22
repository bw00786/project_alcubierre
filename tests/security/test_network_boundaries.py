import pytest
from pydantic import ValidationError

from acprl.acceptance.services import exposed_listeners
from acprl.config import Settings


@pytest.mark.parametrize(
    "override",
    [
        {"ollama_base_url": "https://api.example.com"},
        {"ollama_base_url": "http://localhost.example.com:11434"},
        {"ollama_base_url": "http://localhost@example.com"},
        {"ollama_base_url": "http://192.168.1.20:11434"},
        {"database_url": "postgresql://user:hunter2@db.example.com/acprl"},
        {"redis_url": "redis://0.0.0.0:6379/0"},
        {"otlp_endpoint": "http://collector.example.com:4318"},
    ],
)
def test_non_loopback_services_are_rejected(override):
    with pytest.raises(ValidationError, match="loopback") as error:
        Settings(_env_file=None, **override)
    assert "hunter2" not in str(error.value)


def test_loopback_addresses_are_accepted():
    Settings(_env_file=None, ollama_base_url="http://[::1]:11434", redis_url="redis://127.0.0.1")


def test_wildcard_and_lan_listeners_count_as_exposed():
    output = "p1\nn*:11434\nn127.0.0.1:5432\nn[::1]:5432\nn192.168.1.5:80\n"
    assert exposed_listeners(output) == ["*:11434", "192.168.1.5:80"]


def test_mlflow_telemetry_is_disabled():
    # MLflow's own is_telemetry_disabled() is always true under pytest, so check the switch.
    variables = pytest.importorskip("mlflow.environment_variables")
    assert variables.MLFLOW_DISABLE_TELEMETRY.get()
