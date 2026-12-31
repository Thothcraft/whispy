# `utils.integration_telemetry`

<small>`utils/integration_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/integration_telemetry.py)</small>

Low-cardinality telemetry and structured logs for provider integrations.

**`SYNC_ATTEMPTED`** = `'Integration Sync Attempted'`

**`SYNC_SUCCEEDED`** = `'Integration Sync Succeeded'`

**`SYNC_FAILED`** = `'Integration Sync Failed'`

**`AUTH_REFRESH_ATTEMPTED`** = `'Integration Auth Refresh Attempted'`

**`AUTH_REFRESH_SUCCEEDED`** = `'Integration Auth Refresh Succeeded'`

**`AUTH_REFRESH_FAILED`** = `'Integration Auth Refresh Failed'`

**`GOOGLE_CALENDAR`** = `'Google Calendar'`

**`X`** = `'X'`


## class `IntegrationTelemetryContext`

Decorators: `dataclass(frozen=True)`

- **`integration_name`** = `str`
- **`operation`** = `str`
- **`uid`** = `Optional[str]`
- **`app_platform`** = `Optional[str]`
- **`app_version`** = `Optional[str]`
- **`app_build`** = `Optional[str]`
- **`sync_source`** = `Optional[str]`

## Functions

### `emit_sync_attempted(context: IntegrationTelemetryContext) -> None`

### `emit_sync_succeeded(context: IntegrationTelemetryContext, *, item_count: Optional[int] = None, memories_created: Optional[int] = None) -> None`

### `emit_sync_failed(context: IntegrationTelemetryContext, error: Any, *, provider_status_code: Any = None) -> None`

### `emit_auth_refresh_attempted(context: IntegrationTelemetryContext) -> None`

### `emit_auth_refresh_succeeded(context: IntegrationTelemetryContext) -> None`

### `emit_auth_refresh_failed(context: IntegrationTelemetryContext, error: Any, *, provider_status_code: Any = None) -> None`

### `emit_posthog_event(distinct_id: Optional[str], event: str, properties: Dict[str, Any]) -> None`

Route the integration's closed property dictionary through server capture.

## Internal functions

### `_emit(*, telemetry_event_name: str, context: IntegrationTelemetryContext, status: str, error: Any = None, provider_status_code: Any = None, retryable: Optional[bool] = None, extra: Optional[Dict[str, Any]] = None) -> None`

### `_properties(*, context: IntegrationTelemetryContext, status: str, error: Any, provider_status_code: Any, retryable: Optional[bool], extra: Optional[Dict[str, Any]]) -> Dict[str, Any]`

### `_log_structured(event_name: str, uid: Optional[str], properties: Dict[str, Any]) -> None`

### `_provider_status_code(error: Any, explicit_status_code: Any = None) -> Optional[int]`

### `_error_bucket(error: Any, provider_status_code: Any) -> str`

### `_is_retryable(error: Any, provider_status_code: Optional[int]) -> bool`

### `_bucket_count(value: int) -> str`
