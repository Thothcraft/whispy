# `utils.batch_pipeline.record_seal_backlog`

<small>`utils/batch_pipeline/record_seal_backlog.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_backlog.py)</small>

Refillable newest-first stock repair; canonical proofs are unchanged.

## class `BacklogLane`

Advance the maintenance frontier through attempted backlog rows.

The coordinator refills only when its pending queue is empty. A crash can
repeat the last <=128 candidates. At a normal deadline exit the coordinator
checkpoints the last attempt, leaving any deferred rows for the next run.
Frozen horizons make each finite pass finish despite continuous arrivals.
No account fields or seal-authority decisions are added.

### `__init__(self, client, frontier, *, mode, shard = 0, shards = 1, progress = lambda _: None)`

### `attempted(self, path)`

### `checkpoint_attempted(self, budget)`

### `__call__(self, exclude)`
