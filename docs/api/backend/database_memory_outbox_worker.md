# `database.memory_outbox_worker`

<small>`database/memory_outbox_worker.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_outbox_worker.py)</small>

Bounded consumer for canonical memory projection and vector outbox events.

The canonical Firestore item is always reloaded before an external projection
write.  Event payloads carry only fences and intent; they are never used as a
source of memory content.

Side effects are injected deliberately.  The database layer cannot import the
``utils.memory`` adapters without reversing the backend import hierarchy, and
the worker requires each adapter to return ``True`` before it writes a
``delivered`` acknowledgement.

**`_SUPPORTED_EVENT_TYPES`** = `frozenset({MemoryOutboxEventType.projection_sync.value, MemoryOutboxEventType.vector_sync.value})`

**`_DUE_STATUSES`** = `(MemoryOutboxStatus.pending.value, MemoryOutboxStatus.retryable_failure.value)`

**`_PROVIDER_CONVERGENCE_ATTEMPTS`** = `5`

**`_PROVIDER_STATE_RACE_ERROR`** = `'provider_state_changed_during_delivery'`

**`_PROVIDER_REPAIR_REQUIRED_ERROR_CODES`** = `frozenset({_PROVIDER_STATE_RACE_ERROR, 'projection_upsert_failed', 'projection_delete_failed', 'vector_upsert_failed', '`


## class `CanonicalMemoryOutboxWorkerConfig`

Server-owned bounds for one canonical outbox worker tick.

Decorators: `dataclass(frozen=True)`

- **`worker_id`** = `str`
- **`limit`** = `int`
- **`scan_limit`** = `int`
- **`lease_seconds`** = `int`
- **`max_attempts`** = `int`
- **`base_backoff_seconds`** = `int`
- **`max_backoff_seconds`** = `int`

## class `CanonicalMemoryOutboxSideEffects`

Strict adapters used by the canonical outbox consumer.

Every callback must be idempotent and return exactly ``True`` only when the
desired external state is present.  This explicit contract prevents legacy
best-effort helpers from turning a swallowed provider failure into a
delivered acknowledgement.

Decorators: `dataclass(frozen=True)`

- **`projection_upsert`** = `Callable[[MemoryItem, int], bool]`
- **`projection_delete`** = `Callable[[str, str, int], bool]`
- **`vector_upsert`** = `Callable[[MemoryItem, str], bool]`
- **`vector_delete`** = `Callable[[str, str], bool]`

## class `LeasedMemoryOutboxEvent`

One claimed document plus the ownership epoch required for settlement.

Decorators: `dataclass(frozen=True)`

- **`path`** = `str`
- **`document_id`** = `str`
- **`raw_event`** = `Dict[str, Any]`
- **`worker_id`** = `str`
- **`lease_epoch`** = `int`

## class `_ProcessOutcome` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`settled_reason`** = `str`
- **`side_effect_action`** = `Optional[str]`
- **`stale`** = `bool`
- **`barrier`** = `bool`

## class `_AuthoritativeProjectionState` *(internal)*

Current canonical state whose exact provider effect must converge.

Decorators: `dataclass(frozen=True)`

- **`account_generation`** = `int`
- **`item`** = `Optional[MemoryItem]`
- **`projection_writes_blocked`** = `bool`

### `fence(self) -> Tuple[Any, ...]`

`@property`

## class `_ProcessingFailure(Exception)` *(internal)*

Sanitized processing failure safe to persist on an outbox document.

### `__init__(self, code: str)`

## Functions

### `run_canonical_memory_outbox_worker_tick(*, db_client: Any, uid: str, config: CanonicalMemoryOutboxWorkerConfig, side_effects: CanonicalMemoryOutboxSideEffects, now: Optional[datetime] = None) -> Dict[str, Any]`

Lease, process, and settle at most ``config.limit`` normal outbox events.

This is the production integration seam.  It performs Firestore queries and
ownership-fenced transactions itself; a scheduler or Cloud Run job only
needs to supply a Firestore client, one uid, server-owned bounds, and strict
projection/vector adapters.

### `lease_canonical_memory_outbox_events(*, db_client: Any, uid: str, worker_id: str, limit: int = 25, scan_limit: int = 100, lease_seconds: int = 300, now: Optional[datetime] = None) -> List[LeasedMemoryOutboxEvent]`

Claim due normal events and expired normal-event leases.

Pending and retryable events use the existing ``status, available_at``
Firestore index.  Expired processing leases use the existing
``event_type, status, lease_expires_at`` index.  Candidate scanning and
successful claims are both bounded.

## Internal functions

### `_collect_supported_snapshots(output: Dict[str, Any], snapshots: Iterable[Any], *, collection_path: str) -> None`

### `_candidate_sort_key(path: str, snapshot: Any) -> Tuple[datetime, int, str]`

### `_claim_event_transaction(transaction: Any, db_client: Any, path: str, worker_id: str, now: datetime, lease_expires_at: datetime) -> Optional[LeasedMemoryOutboxEvent]`

### `_is_claimable(raw: Dict[str, Any], *, now: datetime) -> bool`

### `_process_leased_event(*, db_client: Any, requested_uid: str, lease: LeasedMemoryOutboxEvent, side_effects: CanonicalMemoryOutboxSideEffects) -> _ProcessOutcome`

### `_deliver_authoritative_projection_state(*, db_client: Any, event: MemoryOutboxEvent, side_effects: CanonicalMemoryOutboxSideEffects, uid: str, memory_id: str, initial_state: _AuthoritativeProjectionState, use_event_commit_id_on_first_write: bool) -> _ProcessOutcome`

Converge the provider and prove the canonical fence stayed unchanged.

Provider APIs do not expose a shared compare-and-set primitive.  A second
outbox run can therefore publish a newer revision while an older provider
request is in flight.  Reloading after every write and repairing to the
newest authoritative state prevents the older request from winning that
race.  Exhaustion is retryable, and the retry deliberately repairs the
current state even though the original event fence is then stale.

### `_perform_authoritative_side_effect(*, event: MemoryOutboxEvent, side_effects: CanonicalMemoryOutboxSideEffects, uid: str, memory_id: str, state: _AuthoritativeProjectionState, use_event_commit_id: bool) -> str`

### `_is_search_projection_indexable(item: MemoryItem) -> bool`

### `_is_vector_indexable(item: MemoryItem) -> bool`

### `_require_side_effect_success(callback: Callable[[], bool], *, error_code: str) -> None`

### `_load_control_state(*, db_client: Any, uid: str) -> MemoryControlState`

### `_load_memory_item(*, db_client: Any, uid: str, memory_id: str) -> Optional[MemoryItem]`

### `_load_authoritative_projection_state(*, db_client: Any, uid: str, memory_id: str) -> _AuthoritativeProjectionState`

### `_settle_failure(*, db_client: Any, lease: LeasedMemoryOutboxEvent, config: CanonicalMemoryOutboxWorkerConfig, error_code: str, now: datetime, summary: Dict[str, Any]) -> None`

### `_ack_leased_event(*, db_client: Any, lease: LeasedMemoryOutboxEvent, patch: Dict[str, Any]) -> bool`

### `_ack_event_transaction(transaction: Any, db_client: Any, path: str, worker_id: str, lease_epoch: int, patch: Dict[str, Any]) -> bool`

### `_run_transaction(db_client: Any, callback: Callable[..., Any], *args: Any) -> Any`

### `_validate_tick_inputs(*, uid: str, config: CanonicalMemoryOutboxWorkerConfig, side_effects: CanonicalMemoryOutboxSideEffects) -> None`

### `_empty_summary(*, uid: str, config: CanonicalMemoryOutboxWorkerConfig) -> Dict[str, Any]`

### `_snapshot_dict(snapshot: Any) -> Dict[str, Any]`

### `_snapshot_path(snapshot: Any, collection_path: str) -> str`

### `_coerce_timestamp(value: Any) -> Optional[datetime]`

### `_observed_now(value: Optional[datetime]) -> datetime`

### `_safe_nonnegative_int(value: Any) -> int`

### `_enum_value(value: Any) -> Any`
