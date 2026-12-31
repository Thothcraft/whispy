# `database.batch_pipeline_projection_finish`

<small>`database/batch_pipeline_projection_finish.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection_finish.py)</small>

Shared projection finish and follow-up clocks for state transitions.

**`PROJECTION_FINISH_DUE_FIELD`** = `'projection_finish_due_at'`

**`PROJECTION_FINISH_STEP_FIELD`** = `'projection_finish_backoff_step'`

**`PROJECTION_FINISH_ASYNC_CLOCK`** = `-1.0`

**`PROJECTION_FINISH_STATES`** = `('persisted', 'ready')`


## Functions

### `projection_finish_state_fields(state: str | None, now: float, *, async_projection: bool = False) -> dict`

Patch fields for a state move: due now in a finish state, retired otherwise.

Both clocks are stamped on state moves. Async policy retains its negative
finish hint while independent follow-up discovery uses its own due clock.
Callers without a pinned async policy remain due for classification.

### `projection_finish_entry_fields(state: str | None, now: float, *, async_projection: bool = False) -> dict`

The same fields for a whole-document ``set``, where sentinels are not values.
