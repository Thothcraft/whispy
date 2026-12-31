# `database.memory_vector_repair_outbox_worker`

<small>`database/memory_vector_repair_outbox_worker.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_vector_repair_outbox_worker.py)</small>

Canonical vector repair outbox worker (WS-G7).

**`VECTOR_REPAIR_OUTBOX_PENDING_STATUS`** = `'pending'`

**`VECTOR_REPAIR_OUTBOX_IN_PROGRESS_STATUS`** = `'in_progress'`

**`VECTOR_REPAIR_OUTBOX_COMPLETED_STATUS`** = `'completed'`

**`VECTOR_REPAIR_OUTBOX_DEAD_LETTER_STATUS`** = `'dead_letter'`

**`VECTOR_REPAIR_PURGE_EVENT_TYPE`** = `'vector_repair_purge'`

**`_DELETE_REASONS`** = `{'missing_authoritative_item'}`

**`_TOMBSTONE_STATUSES`** = `{'deleted', 'tombstoned', 'purged', MemoryItemStatus.tombstoned.value}`

**`_TOMBSTONE_SOURCE_STATES`** = `{SourceState.missing.value, SourceState.tombstoned.value, SourceState.purged.value}`


## class `VectorRepairOutboxWorkerTickConfig`

Server-owned config for one vector repair outbox worker tick.

The default is intentionally disabled/fail-closed. Cloud Run/Tasks or a
scheduler may construct this from server env/control-plane state, but this
module does not schedule itself or create production infrastructure.

Decorators: `dataclass(frozen=True)`

- **`enabled`** = `bool`
- **`worker_id`** = `str`
- **`limit`** = `int`
- **`lease_seconds`** = `int`
- **`max_attempts`** = `int`

## Functions

### `run_vector_repair_outbox_worker_tick(*, db_client: Any, uid: str, config: VectorRepairOutboxWorkerTickConfig, authoritative_item_loader: Callable[[Dict[str, Any]], Optional[Any]], vector_deleter: Callable[[Dict[str, Any]], Any], vector_repairer: Callable[[Dict[str, Any], Any], Any], now: Optional[datetime] = None, telemetry_emitter: Optional[Callable[[Dict[str, Any]], Any]] = None, telemetry_config: Optional[VectorRepairOutboxTelemetryConfig] = None, backlog: Optional[Dict[str, Any]] = None, duration_ms: Optional[int] = None) -> Dict[str, Any]`

Run one explicit, fake-injectable lease/process/ack worker tick.

This is the Cloud Run/Tasks/scheduler execution contract seam for memory vector
repair outbox work: a caller with server-owned config invokes one bounded
tick for one uid, leases due pending records, processes them through injected
authoritative loader and vector adapter functions, and applies ack/retry/
dead-letter patches through the Firestore ack writer. It is disabled by
default and does not register a production scheduler.

### `lease_vector_repair_purge_outbox_records(*, db_client: Any, uid: str, worker_id: str, limit: int = 25, lease_seconds: int = 300, now: Optional[datetime] = None) -> List[Dict[str, Any]]`

Select and claim pending memory vector repair/purge outbox records.

This is a narrow Firestore/fake-friendly seam for
`users/{uid}/memory_outbox/*`. It intentionally does not start a production
worker. The concurrency contract is: query pending/available records, then
re-read each document before claiming and update only if it is still pending
and still available. Real Firestore deployments should run this read/check/
update in a transaction; this helper keeps the contract injectable and
emulator-testable while production concurrency/IAM validation remains a gate.

Returned records preserve the original pending status so they can be passed
to `process_vector_repair_purge_outbox_records(...)`; the stored document
is marked `in_progress` with lease metadata to prevent duplicate leases.

### `ack_vector_repair_purge_outbox_record(*, db_client: Any, record: Dict[str, Any], patch: Dict[str, Any], now: Optional[datetime] = None) -> Dict[str, Any]`

Apply a worker ack/retry/dead-letter patch to one outbox document.

Supports the patch shape emitted by
`process_vector_repair_purge_outbox_records(...)`: `in_progress`,
`completed`, `pending` retry, or `dead_letter`, with fields such as
`attempt_count`, `last_error`, and `action`. Write failures deliberately
propagate so callers can account for ambiguous acks instead of dropping them.

### `process_vector_repair_purge_outbox_records(records: Iterable[Dict[str, Any]], *, authoritative_item_loader: Callable[[Dict[str, Any]], Optional[Any]], vector_deleter: Callable[[Dict[str, Any]], Any], vector_repairer: Callable[[Dict[str, Any], Any], Any], outbox_updater: Callable[[Dict[str, Any], Dict[str, Any]], Any], max_attempts: int = 3, now: Optional[datetime] = None) -> Dict[str, Any]`

Process prepared memory vector repair/purge outbox records with fake-injected side effects.

This is the first narrow worker seam only. It does not start a background
worker and it does not import or call Pinecone directly. Callers inject the
authoritative item loader, vector delete/repair functions, and outbox patch
writer so unit tests can prove idempotency, tombstone precedence, and retry
semantics without real infrastructure.

## Internal functions

### `_typed_transactional(func: Callable[..., Any]) -> Callable[..., Any]`

Typed shim around firestore.transactional (SDK stub gap).

### `_attach_vector_repair_outbox_worker_telemetry(summary: Dict[str, Any], *, telemetry_emitter: Optional[Callable[[Dict[str, Any]], Any]], telemetry_config: Optional[VectorRepairOutboxTelemetryConfig], backlog: Optional[Dict[str, Any]], duration_ms: Optional[int]) -> Dict[str, Any]`

### `_validate_worker_tick_inputs(*, uid: str, config: VectorRepairOutboxWorkerTickConfig) -> None`

### `_empty_worker_tick_summary(*, uid: str, config: VectorRepairOutboxWorkerTickConfig) -> Dict[str, Any]`

### `_claim_vector_repair_purge_outbox_snapshot(*, db_client: Any, path: str, worker_id: str, now_iso: str, lease_expires_at: str) -> Optional[Dict[str, Any]]`

### `_claim_vector_repair_purge_outbox_snapshot_in_firestore_transaction(transaction: Any, *, db_client: Any, path: str, worker_id: str, now_iso: str, lease_expires_at: str) -> Optional[Dict[str, Any]]`

`@_typed_transactional`

### `_claim_vector_repair_purge_outbox_snapshot_in_transaction(*, transaction: Any, db_client: Any, path: str, worker_id: str, now_iso: str, lease_expires_at: str) -> Optional[Dict[str, Any]]`

### `_claim_vector_repair_purge_outbox_snapshot_without_transaction(*, db_client: Any, path: str, worker_id: str, now_iso: str, lease_expires_at: str) -> Optional[Dict[str, Any]]`

### `_is_claimable_vector_repair_purge_outbox_record(*, record: Dict[str, Any], now_iso: str) -> bool`

### `_lease_patch(*, worker_id: str, now_iso: str, lease_expires_at: str) -> Dict[str, Any]`

### `_decide_delete_or_repair(*, record: Dict[str, Any], authoritative_item: Optional[Any]) -> str`

### `_should_delete_without_authoritative_load(record: Dict[str, Any]) -> bool`

### `_has_tombstone_or_delete_precedence(item: Any) -> bool`

### `_get_item_value(item: Any, key: str) -> Any`

### `_enum_or_raw(value: Any) -> Any`

### `_required_str(value: Dict[str, Any], key: str) -> str`

### `_observed_now(value: Optional[datetime]) -> datetime`

### `_iso_now(value: Optional[datetime]) -> str`
