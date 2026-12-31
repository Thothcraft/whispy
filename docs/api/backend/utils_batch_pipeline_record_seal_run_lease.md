# `utils.batch_pipeline.record_seal_run_lease`

<small>`utils/batch_pipeline/record_seal_run_lease.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_run_lease.py)</small>

One proof coordinator per partition, including duplicate Indexed Job pods.

This maintenance-only lease outlives the Job's hard 1680s ceiling. It never
changes a recording or supplies producer/privacy authority. Children are reaped
before release; a dead coordinator leaves a bounded 1800s recovery wait.

## class `RepairRunLease`

### `__init__(self, client, shard, shards)`

### `acquire(self, now)`

### `release(self)`
