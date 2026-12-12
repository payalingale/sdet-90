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
    
   
           



assert load_int("RETRIES", {"RETRIES": "3"}) == 3


try:
    load_int("RETRIES", {"RETRIES": "three"})
    assert False, "should have raised"
except ConfigError as e:
    print(repr(str(e))) 
    assert "RETRIES" in str(e) and "three" in str(e)
    print(repr(e.__cause__)) 
    assert isinstance(e.__cause__, ValueError)

try:
    load_int("RETRIES", {})
    assert False, "should have raised"
except ConfigError as e:
    assert "RETRIES" in str(e)