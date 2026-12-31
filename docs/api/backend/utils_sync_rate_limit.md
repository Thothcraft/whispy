# `utils.sync.rate_limit`

<small>`utils/sync/rate_limit.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/rate_limit.py)</small>

Privacy-safe response and telemetry primitives for sync rate limits.

**`FAIR_USE_RATE_LIMIT_CODE`** = `'fair_use_restricted'`

**`FAIR_USE_RATE_LIMIT_REASON`** = `'fair_use'`

**`FAIR_USE_RATE_LIMIT_REASON_HEADER`** = `'X-Omi-Rate-Limit-Reason'`

**`DEFAULT_FAIR_USE_RETRY_AFTER_SECONDS`** = `60 * 60`

**`MAX_FAIR_USE_RETRY_AFTER_SECONDS`** = `30 * 24 * 60 * 60`

**`_PLATFORMS`** = `frozenset({'android', 'ios', 'linux', 'macos', 'web', 'windows'})`

**`_FAIR_USE_STAGES`** = `frozenset({'none', 'warning', 'throttle', 'restrict'})`

**`_CLASSIFIER_TYPES`** = `frozenset({'none', 'audiobook', 'podcast', 'prerecorded', 'tv_movie', 'commercial', 'unknown', 'free_exhausted'})`

**`_SUBSCRIPTION_PLANS`** = `PLAN_TYPE_VALUES`

**`_SUBSCRIPTION_STATUSES`** = `frozenset({'active', 'inactive'})`

**`_APP_VERSION_PATTERN`** = `re.compile('^[0-9]{1,4}(?:\\.[0-9]{1,6}){1,3}(?:\\+[A-Za-z0-9._-]{1,32})?$')`

**`_REQUEST_ID_PATTERN`** = `re.compile('^(?:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}|[0-9a-fA-F]{32}`

**`_UID_PATTERN`** = `re.compile('^[A-Za-z0-9_-]{1,128}$')`

**`_REVISION_PATTERN`** = `re.compile('^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$')`


## Functions

### `bounded_fair_use_retry_after(value: object) -> int`

Return a positive, bounded retry interval; legacy missing deadlines retry hourly.

### `fair_use_rate_limit_headers(retry_after: object, base_headers: Optional[Dict[str, str]] = None) -> Dict[str, str]`

### `validated_correlation_id(value: object) -> Optional[str]`

### `build_sync_rate_limit_event(*, uid: object, device_hash: object, app_platform: object, app_version: object, subscription_plan: object, subscription_status: object, fair_use_stage: object, classifier_type: object, retry_after: object, backend_revision: object, correlation_id: object) -> Dict[str, Any]`

Build a fixed-shape event containing only allowlisted or validated values.

### `emit_sync_rate_limit_event(event: Dict[str, Any]) -> None`

Write one exact JSON object so Cloud Logging ingests it as jsonPayload.

### `retry_after_until_next_utc_day() -> int`

## Internal functions

### `_validated_member(value: object, allowed: frozenset[str]) -> str`

### `_validated_device_hash(value: object) -> str`

### `_validated_app_version(value: object) -> str`

### `_validated_pattern(value: object, pattern: re.Pattern[str]) -> str`
