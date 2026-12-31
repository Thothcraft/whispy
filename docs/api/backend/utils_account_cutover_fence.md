# `utils.account_cutover.fence`

<small>`utils/account_cutover/fence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/account_cutover/fence.py)</small>

Generation fence helpers for legacy product writes during account cutover.

Request/WebSocket admission lives in ``access.py``. Helpers here are the
mutation-boundary contract for callers that already own account-scoped work
(background workers, or a future write-transaction seam).

They are intentionally *not* a substitute for Firestore compare-and-swap on
every legacy write path: admission checks can race with ``begin`` while a
handler is in flight. Closing that race for every database write is an
unbounded rewrite and is out of scope for this foundation PR; workers and
explicit fence callers are the enforceable seams shipped here.

## class `AccountCutoverGenerationMismatchError(ValueError)`

### `__init__(self, message: str = 'account generation mismatch')`

## Functions

### `legacy_writes_allowed_for_state(state: AccountCutoverState) -> bool`

Legacy product mutations are only legal while the account remains legacy.

Migrated owners may mutate cells; legacy writes remain fenced.

``rolled_back_stranded`` restores the legacy data plane for reads and new
legacy writes, but still advertises stranded new-backend data. Operators may
keep offline queues quarantined in that state.

### `evaluate_write_fence(record: AccountCutoverRecord, *, expected_account_generation: Optional[int] = None) -> dict[str, Any]`

Return a privacy-safe fence decision shared by assert helpers and tests.

### `assert_legacy_product_write_allowed(record: AccountCutoverRecord, *, expected_account_generation: Optional[int] = None) -> None`

### `background_job_should_skip_account(record: AccountCutoverRecord) -> bool`

Queued/background account jobs skip mutating work while migrating/new.
