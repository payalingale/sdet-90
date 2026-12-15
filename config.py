from dataclasses import dataclass
from load_int import load_int,ConfigError
from parse_duration import parse_duration


TIMEOUT_MIN_MS= 20_000
TIMEOUT_MAX_MS= 50_000
RETRIES_MIN =0
RETIES_MAX = 5

@dataclass(frozen=True)
class Config():
    default_timeout_ms: int
    retires: int