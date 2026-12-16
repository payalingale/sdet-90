from dataclasses import dataclass
from load_int import load_int,ConfigError
from parse_duration import parse_duration


TIMEOUT_MIN_MS= 20_000 #assumptions
TIMEOUT_MAX_MS= 50_000
RETRIES_MIN =0 #assumptions
RETIES_MAX = 5

@dataclass(frozen=True)
class Config():
    default_timeout_ms: int
    retires: int

def load_duration():
    

def load_config(name: str, env: dict, default: int) -> int:
    if name not in env:
        return default
    else:
        parse_duration
