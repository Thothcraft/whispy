# `utils.batch_pipeline.input_retention`

<small>`utils/batch_pipeline/input_retention.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/input_retention.py)</small>

Current staging-input age; legacy admission uses enqueue time, never GCS metadata.

**`STAGING_BUCKET`** = `'based-hardware-batch-pipeline-staging'`

**`REASON`** = `'input_expiring'`


## Functions

### `input_expiring(job: dict) -> bool`

### `staged_at(job: dict) -> float | None`

### `staged_enqueue(job: dict) -> float | None`

### `invalid_staged_clock(job: dict) -> bool`

### `held_input_leg(job: dict) -> str | None`

## Internal functions

### `_clock(value: object) -> float | None`
