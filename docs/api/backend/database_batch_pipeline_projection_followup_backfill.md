# `database.batch_pipeline_projection_followup_backfill`

<small>`database/batch_pipeline_projection_followup_backfill.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection_followup_backfill.py)</small>

One resumable stamping pass, shared by all projection-serving processes.

Deploy unconditional clock writers everywhere before running this pass. Its
cursor and versioned completion marker live in the same namespace as the rows.
Each page commits its stamps and checkpoint atomically; concurrent invocations
cannot advance a stale checkpoint or declare an incomplete pass complete.

**`BACKFILL_VERSION`** = `1`

**`BACKFILL_KEY`** = `f'projection_followup_clock_v{BACKFILL_VERSION}'`


## Functions

### `backfill_ref(client, namespace)`

### `backfill_complete(client, namespace) -> bool`

### `backfill_marker_complete(marker: dict) -> bool`

Trust only this version's completion in the selected store/namespace.

### `stamp_page(store, now: float, *, size: int = 200, apply: bool = False) -> dict`

Inspect at most 200 rows; apply resumes from the last committed page.

No projection receipt, state, payload, or existing backoff clock is changed.
Transactional re-reads fence rows that transitioned since discovery. Failure
leaves the checkpoint unchanged; a retry visits that page again.
