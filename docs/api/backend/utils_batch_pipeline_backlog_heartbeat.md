# `utils.batch_pipeline.backlog_heartbeat`

<small>`utils/batch_pipeline/backlog_heartbeat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/backlog_heartbeat.py)</small>

Strict, transactional heartbeat authority hosted by the existing serving supervisor.

The advisory maintenance lease is deliberately not used: ownership and the gate
write share a transaction, and any error latches this process off until restart.

**`LEASE_KEY`** = `'backlog_heartbeat'`

**`LEASE_SECONDS`** = `120`

**`TICK_SECONDS`** = `20`

**`LAST_HEARTBEAT`** = `Gauge('omi_batch_pipeline_backlog_heartbeat_timestamp_seconds', 'Last durable writer heartbeat')`


## class `HeartbeatAuthority`

### `__init__(self, store, *, clock = time.time, config = WriterConfig.from_env)`

### `tick(self) -> bool`

**Internal methods**

### `_tick(self) -> bool`
