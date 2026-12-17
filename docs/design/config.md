# Config design

## Purpose
load_config reads all settings once at startup and returns a frozen Config object.
If any setting is invalid, it raises ConfigError at startup(when? before or during the test run?).

## Settings

| Setting         | Type     | If missing          | Valid range |
|-----------------|----------|---------------------|-------------|
| DEFAULT_TIMEOUT | duration | Take default values[20s] |               20s to 50s  |
| RETRIES         | int      | take default value[0] |                0 to 3  |

## Interface
- `load_config(env: dict) -> Config`
- Raises: ConfigError

## Decision 1: one error or all errors?
- **Decision:** Rejected All Errors/To save the cost and time 
- **Rejected:** _If Any error comes reject it__
- **Why:** _single error can also be a flag to raise__

## Test list (names only, built tomorrow)
1. test_load_config_valid_values
2. test_load_config_invalid_values
3. test_load_config_invalid_datatypes
4. test_load_config_invalid_range
5. test_load_config_invalid_error_messages
