import pytest
from config import Config, ConfigError, load_config


def test_load_config_valid_values():
    cfg = load_config({"DEFAULT_TIMEOUT": "30s", "RETRIES": "1"})
    assert cfg == Config(default_timeout_ms=30000, retries=1)


def test_load_config_missing_settings_use_defaults():
    assert load_config({}) == Config(default_timeout_ms=20000, retries=0)


def test_load_config_reports_all_errors():
    with pytest.raises(ConfigError) as excinfo:
        load_config({"DEFAULT_TIMEOUT": "99s", "RETRIES": "9"})
    message = str(excinfo.value)
    assert "DEFAULT_TIMEOUT" in message and "RETRIES" in message

def test_config_fixture_loads(config):
    assert isinstance(config,Config)