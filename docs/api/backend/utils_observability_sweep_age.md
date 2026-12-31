# `utils.observability.sweep_age`

<small>`utils/observability/sweep_age.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/sweep_age.py)</small>

Count ancient sweep candidates without changing their durable rows.

**`SKIPPED`** = `Counter('omi_batch_pipeline_sweep_skipped_total', 'Durable rows left unchanged instead of re-enqueued by maintenance swe`


## Functions

### `skip_ancient(row, queue: str, *, now: float) -> bool`
