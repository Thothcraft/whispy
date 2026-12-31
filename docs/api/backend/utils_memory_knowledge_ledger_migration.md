# `utils.memory.knowledge_ledger_migration`

<small>`utils/memory/knowledge_ledger_migration.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/knowledge_ledger_migration.py)</small>

Deterministic, resumable planning for canonical-to-ledger migration.

The planner is side-effect free. Production callers must apply its output
through canonical apply with the current item revision and control head; this
module never writes legacy or canonical collections directly.

**`MAX_LEDGER_MIGRATION_SCAN_ROWS`** = `20000`

**`MAX_LEDGER_MIGRATION_MUTATIONS_PER_RUN`** = `100`

**`MAX_LEDGER_PROMPT_PROJECTION_ROWS`** = `64`


## class `LedgerMigrationAction(str, Enum)`

- **`no_op`** = `'no_op'`
- **`adapt_long_term_history`** = `'adapt_long_term_history'`
- **`adjudicate_short_term`** = `'adjudicate_short_term'`
- **`ignore_inactive`** = `'ignore_inactive'`

## class `LedgerMigrationPlan(BaseModel)`

- **`memory_id`** = `str`
- **`source_revision`** = `int`
- **`action`** = `LedgerMigrationAction`
- **`reason`** = `str`
- **`updates`** = `Dict[str, Any]`
- **`requires_human_or_policy_adjudication`** = `bool`

## class `LedgerMigrationCompletion(BaseModel)`

Auditable proof required before legacy prompt compatibility is disabled.

- **`schema_version`** = `Literal['knowledge_ledger.v1']`
- **`status`** = `str`
- **`completed_at`** = `datetime`
- **`source_head_commit_id`** = `str`
- **`writer_epoch`** = `int`
- **`migrated_long_term_count`** = `int`
- **`adjudicated_short_term_count`** = `int`
- **`blocking_row_count`** = `int`

### `validate_complete(self) -> None`

## class `LedgerPromptProjectionReceipt(BaseModel)`

Bounded sweep receipt, never an independently writable memory store.

The receipt is useful only while its complete canonical-control fence is
still current. Any canonical write, account reset, or source reprocessing
invalidates it immediately and returns readers to compatibility mode until
the next migration sweep publishes a new receipt.

- **`schema_version`** = `Literal['knowledge_ledger_prompt_projection.v1']`
- **`status`** = `Literal['complete']`
- **`uid`** = `str`
- **`generated_at`** = `datetime`
- **`source_head_commit_id`** = `str`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
- **`writer_epoch`** = `int`
- **`legacy_row_count`** = `Literal[0]`
- **`preserved_historical_legacy_count`** = `int`
- **`blocking_row_count`** = `Literal[0]`
- **`scanned_row_count`** = `int`
- **`rows`** = `list[MemoryDB]`

### `validate_authoritative(self, *, uid: str, completion: LedgerMigrationCompletion, control: MemoryControlState) -> None`

## class `LedgerMigrationPublicationError(RuntimeError)`

The cutover sweep could not prove one complete bounded snapshot.

## class `LedgerMigrationSweepResult(BaseModel)`

- **`uid`** = `str`
- **`scanned_row_count`** = `int`
- **`migrated_long_term_count`** = `int`
- **`adjudicated_short_term_count`** = `int`
- **`already_ledger_count`** = `int`
- **`preserved_historical_legacy_count`** = `int`
- **`remaining_live_legacy_count`** = `int`
- **`authorization_revoked`** = `bool`
- **`receipt`** = `LedgerPromptProjectionReceipt | None`

## Functions

### `publish_ledger_migration_cutover(uid: str, *, db_client: Any, publication_authorizer: Callable[[], bool], mutation_authorizer: Callable[[str], bool] | None = None, migrated_long_term_count: int, adjudicated_short_term_count: int, completed_at: datetime | None = None) -> LedgerPromptProjectionReceipt`

Production cutover authority for the migration/daily reconciliation sweep.

This is intentionally not an HTTP or ordinary memory-write verb. It scans
the complete compatibility union once, rejects every surviving legacy row,
constructs the deterministic bounded prompt projection, then atomically
joins completion and receipt to the still-current canonical control fence.
The required authorizer is evaluated only after that complete proof scan
and immediately before the atomic publication transaction is opened.

### `rollback_ledger_writer_to_compatibility(uid: str, *, db_client: Any, rollback_authorizer: Callable[[], bool], completed_at: datetime | None = None) -> MemoryControlState`

Fence ledger writers and restore the compatibility union without rewriting rows.

This bridge rollback is intentionally control-plane-only. Ledger rows,
preserved generated history, evidence, and prompt receipts remain durable;
compatibility readers resume their explicit mixed-schema union.

### `run_ledger_migration_sweep(uid: str, *, db_client: Any, mutation_authorizer: Callable[[str], bool], publication_authorizer: Callable[[], bool], publish: bool, completed_at: datetime | None = None) -> LedgerMigrationSweepResult`

Resumable production sweep used by the canonical maintenance job.

Each live canonical legacy row is adapted through the normal canonical
apply transaction. Already-adapted rows are idempotent resume points.
Inactive/archive legacy rows are deliberately preserved for explicit
historical export/query and never rewritten merely to satisfy prompt
cutover. Every canonical mutation requires a fresh affirmative decision
from ``mutation_authorizer``; revocation stops the resumable sweep before
the next write. Publication occurs only after a fresh complete proof scan.

### `read_ledger_migration_completion(uid: str, *, db_client: Any) -> Optional[LedgerMigrationCompletion]`

Fail closed unless completion belongs to the current stable ledger epoch.

### `read_ledger_prompt_projection_receipt(uid: str, *, db_client: Any, completion: LedgerMigrationCompletion) -> Optional[LedgerPromptProjectionReceipt]`

Read an O(1), generation-fenced proof and bounded prompt projection.

### `plan_ledger_migration(item: MemoryItem) -> LedgerMigrationPlan`

Return one deterministic migration decision without touching storage.

### `migration_marker(plan: LedgerMigrationPlan) -> Optional[str]`

Stable per-row resume marker for an authorized batch runner.

### `apply_ledger_migration_plan(uid: str, plan: LedgerMigrationPlan, *, db_client: Any) -> MemoryItem`

Apply one previously planned row through canonical transaction fences.

## Internal functions

### `_prompt_eligible(row: MemoryDB) -> bool`

### `_legacy_prompt_serving(row: MemoryDB) -> bool`

### `_bounded_prompt_projection(rows: list[MemoryDB]) -> list[MemoryDB]`

### `_read_control(uid: str, *, db_client: Any, transaction: Any = None) -> MemoryControlState`

### `_same_control_fence(left: MemoryControlState, right: MemoryControlState) -> bool`

### `_same_writer_transition_authority(left: MemoryControlState, right: MemoryControlState) -> bool`

Compare the transition fence while allowing its authorized drain to advance the head.

### `_content_free_union_record(row: MemoryDB) -> dict[str, Any]`

Return bounded lifecycle metadata for a proof digest, never memory content.

### `_content_free_union_digest(rows: list[dict[str, Any]]) -> str`

### `_subject_scope(item: MemoryItem) -> MemorySubjectScope`
