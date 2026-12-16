from dataclasses import dataclass
from load_int import load_int,ConfigError,load_int_or_default
from parse_duration import parse_duration


TIMEOUT_MIN_MS= 20_000 #assumptions
TIMEOUT_MAX_MS= 50_000
RETRIES_MIN =0 #assumptions
RETRIES_MAX = 3

@dataclass(frozen=True)
class Config():
    default_timeout_ms: int
    retries: int

def load_duration(name:str,env:dict,default:str)->int:
    if name not in env:
        return parse_duration(default)
    value = env[name]
    try:
        return parse_duration(value)
    except ValueError as err:
        raise ConfigError(f"{name}={value!r} is not a valid duration (use e.g. '30s' or '1500ms')") from err

def load_config(env:dict) -> Config:
    errors = []
    try:
        timeout = load_duration('DEFAULT_TIMEOUT',env,default='20s')
    except ConfigError as err:
        errors.append(str(err))
    else:
        if not TIMEOUT_MIN_MS <= timeout <= TIMEOUT_MAX_MS:
            errors.append(f"DEFAULT_TIMEOUT={timeout}ms is outside {TIMEOUT_MIN_MS}-{TIMEOUT_MAX_MS}ms")

    try:
        retries = load_int_or_default('RETRIES',env,default=0)
    except ConfigError as err:
        errors.append(str(err))
    else:
        if not RETRIES_MIN<=retries<=RETRIES_MAX:
            errors.append(f'RETRIES={retries} doesnt match with {RETRIES_MIN}-{RETRIES_MAX}')

    if errors:
        raise ConfigError('; '.join(errors))
    return  Config(default_timeout_ms = timeout,retries = retries)


