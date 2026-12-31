# `utils.batch_pipeline.ready_discovery`

<small>`utils/batch_pipeline/ready_discovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/ready_discovery.py)</small>

Durable, ceiling-bounded owner passes with a cooperative tick deadline.

**`_TRANSIENT_CLIENT`** = `(FailedPrecondition, Aborted, ResourceExhausted, Cancelled)`


## class `ReadyDiscovery`

### `__init__(self, store, source)`

### `retry(self, error)`

### `page(self)`

### `owners(self, page)`

### `next_owner(self, page)`

### `finish(self, page)`

### `log(self, owners, more, wrapped, budget_spent = 0, missing_owner_id = 0)`
