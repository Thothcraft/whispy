# `utils.observability.finalization`

<small>`utils/observability/finalization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/finalization.py)</small>

Bounded failure diagnostics for persisted conversation finalization.

**`RECORD_REGISTER_REFUSED`** = `Counter('omi_record_register_refused_total', 'Batch recording registration refused during conversation finalization')`

**`FINALIZATION_FAILURES_TOTAL`** = `Counter('omi_capture_finalization_failures_total', 'Persisted conversation finalization failures by bounded reason.', ['`

**`_MEMORY_FENCE_DETAILS`** = `frozenset({'Memory writes are globally paused'})`

**`_MEMORY_CONFIG_DETAILS`** = `frozenset({'Memory write control is invalid'})`

**`_STALE_FINALIZER_CODES`** = `frozenset({'fanout_completion_conflict', 'fanout_lease_conflict', 'missing_conversation_fanout_claim_conflict'})`

**`_PROVIDER_MODULE_PREFIXES`** = `('anthropic', 'google.api_core', 'httpx', 'openai', 'requests')`

**`_PROVIDER_EXCEPTION_NAMES`** = `frozenset({'APIConnectionError', 'APIError', 'APITimeoutError', 'ConnectError', 'ConnectionError', 'HTTPStatusError', 'R`


## class `FinalizationFailureReason(str, Enum)`

Closed, low-cardinality reasons safe for metrics and logs.

- **`memory_fence`** = `'memory_fence'`
- **`memory_config`** = `'memory_config'`
- **`byok_provider`** = `'byok_provider'`
- **`provider`** = `'provider'`
- **`stale`** = `'stale'`
- **`processing`** = `'processing'`

## Functions

### `finalization_diagnostic_id(value: str) -> str`

Stable correlation key for logs, without exposing a stored identifier.

### `classify_finalization_failure(error: BaseException) -> FinalizationFailureReason`

Map arbitrary exceptions onto a stable reason vocabulary.

Exception messages may contain transcript or provider response content and
must never become labels or log fields. Only the two exact, source-owned
memory fence details are inspected.

### `record_finalization_failure(reason: FinalizationFailureReason) -> None`

Record diagnostics without ever changing finalization behavior.
