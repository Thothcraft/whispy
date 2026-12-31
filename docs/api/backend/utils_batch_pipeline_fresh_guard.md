# `utils.batch_pipeline.fresh_guard`

<small>`utils/batch_pipeline/fresh_guard.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/fresh_guard.py)</small>

Leader-owned, once-a-minute fresh-delivery samples. Scrapes never do IO.

**`PREFIX`** = `'omi_batch_pipeline_fresh_'`

**`METRICS`** = `{'committed_window_total': 'Fresh results committed 10–20 minutes before the sample', 'unprojected_window_total': 'Fresh`


## class `FreshGuard`

### `__init__(self, registry)`

### `describe(self)`

### `deactivate(self)`

### `refresh(self, store)`

### `collect(self)`

## Functions

### `enabled() -> bool`
