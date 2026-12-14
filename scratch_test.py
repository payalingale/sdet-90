import pytest
from load_int import ConfigError, load_int


def load_int_or_default(name: str, env: dict, default: int) -> int:
    if name not in env:
        return default
    else:
        return load_int(name=name,env=env)


def test_missing_uses_default():
    assert load_int_or_default("RETRIES", {}, default=3) == 3


def test_present_value_wins():
    assert load_int_or_default("RETRIES", {"RETRIES": "5"}, default=3) == 5


def test_default_never_hides_a_bad_value():
    with pytest.raises(ConfigError):
        load_int_or_default("RETRIES", {"RETRIES": "abc"}, default=3)

def test_missing_among_other_keys_uses_default():
    assert load_int_or_default("RETRIES", {"PORT": "8080"}, default=3) == 3