# `utils.memory.vector_search_telemetry`

<small>`utils/memory/vector_search_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/vector_search_telemetry.py)</small>

Canonical vector search telemetry module (WS-G8a).

Neutral ``vector_search_telemetry`` is the source of truth. Legacy
Canonical vector search telemetry.

**`VECTOR_SEARCH_COMPONENT`** = `'vector_search'`

**`_ALLOWED_LABEL_KEYS`** = `{'component', 'consumer', 'surface', 'mode', 'status', 'reason', 'event_type'}`


## class `VectorSearchTelemetryConfig`

Fake-injectable low-cardinality telemetry config for hydrated memory vector search.

This seam deliberately builds deterministic payloads and accepts an injected
emitter instead of importing a production metrics client. Payload labels are
bounded to static buckets and must not include uid, memory_id, vector_id, raw
query text, raw error text, idempotency keys, or other high-cardinality values.

Decorators: `dataclass(frozen=True)`

- **`enabled`** = `bool`
- **`component`** = `str`
- **`consumer`** = `str`
- **`surface`** = `str`
- **`mode`** = `str`

## Functions

### `emit_memory_vector_search_telemetry(*, search_summary: Mapping[str, Any], emitter: Callable[[Dict[str, Any]], Any], config: VectorSearchTelemetryConfig) -> Dict[str, Any]`

Emit low-cardinality metrics/events for one hydrated memory vector search.

Emitter failures are returned in a deterministic summary and never raised, so
telemetry outages do not mask a successfully fail-closed/filtered search result.

## Internal functions

### `_build_memory_vector_search_telemetry_payloads(*, search_summary: Mapping[str, Any], config: VectorSearchTelemetryConfig) -> List[Dict[str, Any]]`

### `_metric(name: str, value: int, labels: Dict[str, str]) -> Dict[str, Any]`

### `_event(name: str, labels: Dict[str, str], fields: Dict[str, Any]) -> Dict[str, Any]`

### `_sanitize_payload(payload: Dict[str, Any]) -> Dict[str, Any]`

### `_bounded_label(raw: Any) -> str`

### `_safe_int(raw: Any) -> int`

### `_telemetry_result(*, enabled: bool) -> Dict[str, Any]`
