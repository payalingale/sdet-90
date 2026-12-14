from dataclasses import FrozenInstanceError,dataclass
import pytest


@dataclass(frozen=True)
class Config:
    default_timeout_ms: int
    retries : int

def test_config_holds_value():
    cfg = Config(default_timeout_ms=5000,retries=2)
    assert cfg.default_timeout_ms == 5000
    assert cfg.retries == 2

def test_config_cannot_be_changed():
    cfg = Config(default_timeout_ms=5000, retries=2)
    with pytest.raises(FrozenInstanceError):
        cfg.retries=10
    

