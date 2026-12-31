# `database.memory_vector_repair_outbox_telemetry`

<small>`database/memory_vector_repair_outbox_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_vector_repair_outbox_telemetry.py)</small>

Canonical vector repair outbox worker telemetry (WS-G7).

**`VECTOR_REPAIR_OUTBOX_WORKER_COMPONENT`** = `'vector_repair_outbox_worker'`

**`_ALLOWED_LABEL_KEYS`** = `{'worker_component', 'status', 'action', 'reason', 'event_type'}`


## class `VectorRepairOutboxTelemetryConfig`

Low-cardinality telemetry config for the memory vector repair outbox worker.

This seam intentionally accepts an injected emitter so unit tests, Cloud Run
log adapters, Prometheus/OpenTelemetry bridges, or alert-rule renderers can
consume the same deterministic payloads without importing a production metrics
client here. Labels are bounded and must not contain uid/vector/memory/record
identifiers.

Decorators: `dataclass(frozen=True)`

- **`enabled`** = `bool`
- **`worker_component`** = `str`

## Functions

### `emit_vector_repair_outbox_worker_telemetry(*, tick_summary: Mapping[str, Any], emitter: Callable[[Dict[str, Any]], Any], config: VectorRepairOutboxTelemetryConfig, backlog: Optional[Mapping[str, Any]] = None, duration_ms: Optional[int] = None) -> Dict[str, Any]`

Emit low-cardinality metrics/events for one worker tick.

Emission failures are returned in a deterministic summary and are never raised
to callers. This preserves the worker cleanup/ack result even when the central
metrics/log sink is unavailable.

## Internal functions

### `_build_vector_repair_outbox_worker_telemetry_payloads(*, tick_summary: Mapping[str, Any], config: VectorRepairOutboxTelemetryConfig, backlog: Mapping[str, Any], duration_ms: Optional[int]) -> List[Dict[str, Any]]`

### `_metric(name: str, value: int, labels: Dict[str, str]) -> Dict[str, Any]`

### `_event(name: str, labels: Dict[str, str], fields: Dict[str, Any]) -> Dict[str, Any]`

### `_sanitize_payload(payload: Dict[str, Any]) -> Dict[str, Any]`

### `_reason_bucket_from_summary(tick_summary: Mapping[str, Any]) -> str`

### `_bounded_action(raw: Any) -> str`

### `_bounded_label(raw: Any) -> str`

### `_safe_int(raw: Any) -> int`

### `_telemetry_result(*, enabled: bool) -> Dict[str, Any]`
