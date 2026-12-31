# `database.finalization_due_marker_sweep`

<small>`database/finalization_due_marker_sweep.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/finalization_due_marker_sweep.py)</small>

Re-mark stale queued/leased finalization jobs that lost their due marker.

A job without ``reconcile_after_at`` is never selected by replay, so it can sit
forever. This bounded sweep gives such jobs a due marker; the normal replay
ladder then dispatches, claims or fences them. Lives beside the jobs ledger so the
ledger module stays within its line budget.

**`LISTEN_FINALIZATION_DUE_MARKER_SWEEP_TOTAL`** = `Counter('listen_finalization_due_marker_sweep_total', 'Queued or leased finalization jobs older than 24h without a due m`

**`FINALIZATION_DUE_MARKER_STALE_AFTER`** = `timedelta(hours=24)`

**`FINALIZATION_DUE_MARKER_PAGE_SIZE`** = `50`

**`_DUE_MARKER_SWEEP_EXCLUDED_KINDS`** = `frozenset({'listen_quiet_check', 'conversation_merge'})`


## Functions

### `count_sweep_outcome(outcome: object, count: int = 1) -> None`

Add ``count`` to the sweep counter under a closed outcome label.

### `remark_missing_due_markers(*, now: datetime | None = None, stale_after: timedelta = FINALIZATION_DUE_MARKER_STALE_AFTER, limit: int = FINALIZATION_DUE_MARKER_PAGE_SIZE, firestore_client: Any = None) -> dict[str, int]`

Re-mark queued/leased jobs older than ``stale_after`` that have no due marker.

A bounded page per status, rotated through a persisted cursor over the
existing status + created_at index, so no new composite index is needed.
Each row is re-read and re-checked inside its own transaction.

## Internal functions

### `_advance_cursor_txn(transaction: Any, doc_ref: Any, expected_generation: int, path: str | None, now: datetime) -> bool`

CAS on the persisted generation, like the stale-processing sweep cursor.

### `_restore_missing_due_marker_txn(transaction: Any, job_ref: Any, cutoff: datetime, now: datetime) -> str`
