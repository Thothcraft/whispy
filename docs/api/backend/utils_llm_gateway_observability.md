# `utils.llm.gateway_observability`

<small>`utils/llm/gateway_observability.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/gateway_observability.py)</small>

**`LLM_GATEWAY_BACKEND_EVENT`** = `'llm_gateway_backend_event'`

**`LLM_GATEWAY_OBSERVABILITY_LOGS_ENABLED_ENV`** = `'OMI_LLM_GATEWAY_OBSERVABILITY_LOGS_ENABLED'`

**`_GATEWAY_MODE_SERVING`** = `'serving'`

**`_GATEWAY_MODE_FALLBACK`** = `'fallback'`

**`_GATEWAY_MODE_DIRECT_EXCEPTION`** = `'direct_exception'`

**`_GATEWAY_MODE_SHADOW`** = `'shadow'`

**`_LABEL_MAX_LENGTH`** = `128`

**`_SAFE_LABEL_CHARS`** = `frozenset('._:-')`

**`_OBSERVATION_WARNING_INTERVAL_SECONDS`** = `60.0`


## Functions

### `record_gateway_request_result(*, feature: str, outcome: str, reason: str, route: str = 'chat_structured', mode: str | None = None, request_id: str = 'unknown', credential_source: str = 'unknown') -> None`

### `record_direct_exception_surface(*, surface: str, reason: str = 'acknowledged') -> None`

## Internal functions

### `_mode_for_outcome(outcome: str) -> str`

### `_log_gateway_event(*, kind: str, feature: str, mode: str, outcome: str, reason: str, field: str, route: str, request_id: str, credential_source: str) -> None`

### `_report_observation_failure(stage: str) -> None`

### `_observability_logs_enabled() -> bool`

### `_service_label() -> str`

### `_safe_label(value: object, *, default: str = 'unknown') -> str`
