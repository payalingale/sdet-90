import pytest
from load_int import load_int,ConfigError


def test_load_int_rejects_non_numbers():
    with pytest.raises(ConfigError) as excinfo:
        load_int("RETIRES",{"RETRIES":'three'})
        message = str(excinfo.value)
        assert "RETRIES" in message and "three" in message
        assert isinstance(excinfo.value.__cause__, ValueError)

def test_load_int_returns_int():
   assert load_int("RETRIES",{"RETRIES":3}) == 3

def test_load_int_missing_key():
    with pytest.raises(ConfigError) as excinfo:
        load_int("RETRIES",{})
    assert "RETRIES" in str(excinfo.value)
    assert isinstance(excinfo.value.__cause__,KeyError)