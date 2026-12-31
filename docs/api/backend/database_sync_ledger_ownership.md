# `database.sync_ledger_ownership`

<small>`database/sync_ledger_ownership.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_ledger_ownership.py)</small>

Pure ledger ownership checks shared by sync mutations and GPU batch fences.

Keep storage clients and sync orchestration out of this module so checking a
batch owner does not pull Cloud Tasks into the GPU worker import closure.

**`BATCH_PARTIAL_STATUS`** = `'partial'`


## Functions

### `ledger_owner_matches(existing: Dict[str, Any], job_id: str, run_token: str | None, run_epoch: int | None = None, *, allow_batch: bool = False) -> bool`

Return whether a worker still owns this ledger mutation boundary.

Tokenless callers are admission/recovery exceptions only. They may mutate a
claim that has never been bound, but can never overwrite a live worker that
has recorded a run token.

### `batch_projection_ledger_owner_matches(existing: Dict[str, Any], job_id: str, run_token: str | None, run_epoch: int | None) -> bool`

Explicit batch owner check; ordinary legacy mutations never use it.
