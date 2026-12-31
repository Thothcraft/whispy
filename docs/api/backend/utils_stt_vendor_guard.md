# `utils.stt.vendor_guard`

<small>`utils/stt/vendor_guard.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/vendor_guard.py)</small>

Typed quota errors, a per-endpoint circuit breaker, and vendor burn metrics.

Shared by ``utils.stt.pre_recorded`` (STT) and ``utils.stt.batch_language`` (LID);
imports nothing from those modules so both can import it without cycles.

**`MODULATE_PROVIDER`** = `'modulate'`

**`ENDPOINT_STT`** = `'stt'`

**`ENDPOINT_LID`** = `'lid'`

**`QUOTA_HTTP_STATUSES`** = `frozenset({401, 402, 403})`

**`QUOTA_BODY_MARKER`** = `'insufficient credits'`

**`BREAKER_FAILURE_THRESHOLD`** = `5`

**`BREAKER_WINDOW_SECONDS`** = `60.0`

**`BREAKER_OPEN_SECONDS`** = `60.0`

**`BREAKER_TRIAL_TIMEOUT_SECONDS`** = `360.0`

**`BREAKER_OPEN_GAUGE`** = `Gauge('omi_prerecorded_vendor_breaker_open', 'Prerecorded vendor circuit breaker open (1) or closed (0)', ['provider', '`

**`VENDOR_AUDIO_SECONDS`** = `Counter('omi_prerecorded_vendor_audio_seconds_total', 'Audio seconds sent to the prerecorded vendor per POST', ['provide`

**`VENDOR_PAYLOAD_BYTES`** = `Counter('omi_prerecorded_vendor_payload_bytes_total', 'Audio payload bytes attempted per prerecorded POST, including ret`


## class `ModulateQuotaError(RuntimeError)`

Non-retryable vendor quota/auth rejection (401/402/403/429 or credits body).

Stays a RuntimeError subclass with the historical 'Modulate transcription failed'
prefix in raisers so existing callers and retryable-failure semantics are unchanged.

### `__init__(self, message: str, *, breaker_open: bool = False)`

## class `_EndpointBreaker` *(internal)*

### `__init__(self)`

### `evict(self, now: float) -> None`

## Functions

### `is_quota_error(exc: BaseException) -> bool`

### `breaker_allows(endpoint: str) -> bool`

False while open; the first call after the open window acquires the single trial.

### `record_breaker_success(endpoint: str) -> None`

### `record_breaker_quota_error(endpoint: str, budget: bool = False) -> None`

`budget` marks an account out-of-credits refusal; the open breaker then reports that outcome.

### `breaker_refuses(endpoint: str) -> bool`

Pure read of what ``breaker_allows`` would answer, without acquiring the half-open trial.

Batch vendor health's kill-switch view (BATCH_VENDOR_HEALTH_ENABLED=false) reads this.

### `breaker_budget_exhausted(endpoint: str) -> bool`

### `quota_failures_in_window(endpoint: str) -> int`

Quota failures inside the breaker window; pure read, never opens or acquires.

A single refusal does not open the breaker, but it is still the credit/auth
degradation signal the empty-success guard needs.

### `record_breaker_other_failure(endpoint: str) -> None`

A non-quota failure proves nothing about credits: release a half-open trial, keep the breaker open.

### `record_vendor_burn(endpoint: str, outcome: str, seconds: float, *, provider: str = MODULATE_PROVIDER) -> None`

Count one bounded vendor attempt; existing callers retain the Modulate default.

### `record_vendor_payload(provider: str, endpoint: str, size: int) -> None`

Count the unchanged audio body at the POST boundary, never content or identity.

This is attempted payload, not confirmed network delivery: a connection failure
can send fewer bytes. Fixed pairs bound cardinality independently of callers.

### `reset_vendor_guard_for_tests() -> None`

Reset breaker state and zero the gauges; tests only.

## Internal functions

### `_breaker_for(endpoint: str) -> _EndpointBreaker`

### `_set_gauge(endpoint: str, value: int) -> None`
