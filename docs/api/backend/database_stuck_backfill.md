# `database.stuck_backfill`

<small>`database/stuck_backfill.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/stuck_backfill.py)</small>

Snapshot-fenced, metadata-only historical noise close and restore.

No decoder, content rewrite, deletion, provider or delivery call lives here.
The caller must have an approved private plan for the exact row revision.

**`MARKER`** = `'stuck_noise_close'`

**`POLICY`** = `'silent_backfill_v1'`

**`_FIELDS`** = `('status', 'discarded', TERMINAL_NO_DERIVED_EFFECTS_FIELD)`


## class `BackfillConflict(RuntimeError)`

Closed reason codes only; never include identities or content.

## Functions

### `revision(snapshot: Any) -> str | None`

### `session_revision(transaction: Any, user: Any, row: dict[str, Any]) -> str | None`

### `close_noise(uid: str, cid: str, *, expected_revision: str, cutoff: datetime, expected_session_revision: str | None, run_id: str, firestore_client: Any = None) -> str`

### `restore_noise(uid: str, cid: str, *, expected_closed_revision: str, run_id: str, firestore_client: Any = None) -> None`

### `reserve_admission(run_id: str, digest: str, modeled_usd: float, *, firestore_client: Any = None) -> float`

Read the durable kill switch and reserve one globally paced admission.

Returns a delay without writing when another admission owns the interval.
Crashes consume the reserved slot/budget; they cannot exceed it.

## Internal functions

### `_fences(transaction: Any, client: Any, user: Any, uid: str, cid: str, row: dict[str, Any], cutoff: datetime, expected_session_revision: str | None, now: datetime) -> None`

### `_close_txn(transaction: Any, client: Any, uid: str, cid: str, expected_revision: str, cutoff: datetime, expected_session_revision: str | None, run_id: str, now: datetime) -> None`

### `_restore_txn(transaction: Any, client: Any, uid: str, cid: str, expected_closed_revision: str, run_id: str, now: datetime) -> None`

### `_reserve_txn(transaction: Any, ref: Any, digest: str, modeled_usd: float, now: datetime) -> float`
