# `utils.memory.short_term_promotion`

<small>`utils/memory/short_term_promotion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/short_term_promotion.py)</small>

Retention, bounded intake decisions and canonical outbox delivery.

Dream owns retrospective semantic cleanup. This worker completes explicit,
receipted submissions and retries ordinary observation intake independently of
Dream's cleanup eligibility, while preserving canonical disposition fences.

## class `CanonicalShortTermLifecycleReport`

Decorators: `dataclass`

- **`uid`** = `str`
- **`skipped_reason`** = `Optional[str]`
- **`lifecycle_created_count`** = `int`
- **`lifecycle_existing_count`** = `int`
- **`lifecycle_terminal_count`** = `int`

## class `CanonicalShortTermMaintenanceReport`

Decorators: `dataclass`

- **`uid`** = `str`
- **`skipped_reason`** = `Optional[str]`
- **`required_processing`** = `Optional[RequiredMemoryProcessingReport]`
- **`required_intake`** = `Optional[RequiredIntakeCompletion]`
- **`observations`** = `Optional[ObservationIntakeCompletion]`
- **`lifecycle`** = `Optional[CanonicalShortTermLifecycleReport]`
- **`outbox`** = `Optional[Dict[str, Any]]`

### `promoted_count(self) -> int`

`@property`

### `routed_count(self) -> int`

`@property`

## Functions

### `run_canonical_short_term_ttl_lifecycle(uid: str, *, db_client: Any = None, now: Optional[datetime] = None, run_id: str, limit: Optional[int] = None, job_budget_guard: Optional[Callable[[], None]] = None) -> CanonicalShortTermLifecycleReport`

Audit expiry and settle indexed Short-term items through canonical L2 apply.

### `run_canonical_short_term_maintenance(uid: str, *, db_client: Any = None, now: Optional[datetime] = None, run_id: str, required_processor: Optional[RequiredMemoryProcessor] = None, required_processing_attempt_lease_seconds: int = REQUIRED_PROCESSING_ATTEMPT_LEASE_SECONDS, required_processing_result_guard: Optional[Callable[[], None]] = None, required_processing_limit: int = 0, job_budget_guard: Optional[Callable[[], None]] = None) -> CanonicalShortTermMaintenanceReport`

Drain prior projections, run maintenance phases, then project their commits.

### `async run_canonical_short_term_maintenance_async(uid: str, *, db_client: Any = None, now: Optional[datetime] = None, run_id: str, required_processor: Optional[RequiredMemoryProcessor] = None, observation_planner = None, required_processing_attempt_lease_seconds: int = REQUIRED_PROCESSING_ATTEMPT_LEASE_SECONDS, required_processing_result_guard: Optional[Callable[[], None]] = None, required_processing_limit: int = 0, job_budget_guard: Optional[Callable[[], None]] = None) -> CanonicalShortTermMaintenanceReport`

Drain prior projections, run maintenance phases, then project their commits.

## Internal functions

### `_coerce_aware_utc(value: datetime) -> datetime`

### `_delete_atom_projection_and_citations(uid: str, memory_id: str, *, db_client: Any) -> bool`

Delete every keyword/KG/review projection owned by one canonical memory.

### `_canonical_outbox_side_effects(*, db_client: Any) -> CanonicalMemoryOutboxSideEffects`

### `_canonical_outbox_worker_config(*, run_id: str, event_limit: int = 100) -> CanonicalMemoryOutboxWorkerConfig`

### `_drain_canonical_outbox(uid: str, *, db_client: Any, run_id: str, now: datetime, max_ticks: int = 5, job_budget_guard: Optional[Callable[[], None]] = None) -> Dict[str, Any]`

Drain a bounded pass, not just one page, so one maintenance run projects its own commits.

### `_merge_canonical_outbox_summaries(*summaries: Dict[str, Any]) -> Dict[str, Any]`

Combine independently bounded outbox passes into one maintenance report.

### `async _drain_canonical_outbox_async(uid, *, db_client, run_id, now, job_budget_guard = None)`

Borrow a DB worker for one delivery tick, never for an entire drain.
