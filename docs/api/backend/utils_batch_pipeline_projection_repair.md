# `utils.batch_pipeline.projection_repair`

<small>`utils/batch_pipeline/projection_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_repair.py)</small>

Bounded owner-only repair of committed results; planning never resolves policy.

**`OPERATION`** = `'batch-projection-repair-v1'`

**`ACTIVE`** = `{'pending', 'persisted', 'ready'}`


## Functions

### `plan_owner(store, owner_id: str, *, max_units: int = 1000, lookback_units: int = 100) -> dict`

### `apply_owner(projector, plan: dict) -> dict`
