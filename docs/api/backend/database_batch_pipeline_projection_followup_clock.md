# `database.batch_pipeline_projection_followup_clock`

<small>`database/batch_pipeline_projection_followup_clock.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection_followup_clock.py)</small>

Independent follow-up scheduling hints; never a receipt or completion fence.

**`DUE_FIELD`** = `'projection_followup_due_at'`

**`STATES`** = `('persisted', 'ready')`

**`MAX_DELAY_SECONDS`** = `60.0`


## Functions

### `state_fields(state: str | None, now: float, *, entry: bool = False) -> dict`

### `defer_unchanged(store, segment: str, expected: dict, now: float, delay: float) -> bool`

One bounded hint write after an incomplete, validated follow-up attempt.

Exact result preimage equality fences concurrent receipt/state/wake writes.
Another replica cannot slide an already-future deadline. Dependency changes
outside this row need no wake contract: the fixed maximum is 60 seconds.
No policy, receipt, owner, ledger, content or customer field is changed.
