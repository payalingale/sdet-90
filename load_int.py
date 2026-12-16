class ConfigError(Exception):
    pass


def load_int(name: str, env: dict) -> int:
    try:
       value = env[name]
    except KeyError as err:
     raise ConfigError(f'{name} is not set') from err
    try:
       value = int(value)
       return value
    except ValueError as err:
     raise ConfigError(f'{name}={value!r} is not valid integer')from err


def load_int_or_default(name: str, env: dict, default: int) -> int:
    if name not in env:
        return default
    else:
        return load_int(name=name,env=env)