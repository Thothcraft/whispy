# `database.lifecycle_metrics_queries`

<small>`database/lifecycle_metrics_queries.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/lifecycle_metrics_queries.py)</small>

Indexed, capped reads for lifecycle alarms. No identity leaves these functions.

**`VENDOR_HELD_COUNT_LIMIT`** = `100000`

**`PROVIDER_STAGE_STATES`** = `('provider_pending', 'provider_running')`

**`PROVIDER_STAGE_COUNT_LIMIT`** = `1000000`


## Functions

### `record_pending(client, namespace, now)`

### `nojob(client, namespace)`

### `enrichment(client, now)`

### `blocked_byok(client, now)`

### `enrichment_summary_repair(client)`

### `vendor_held(client, namespace, now)`

Capped vendor_held counts by hold reason and the oldest held row's age, for the held gauges.

Counts are equality-only aggregations (index merging; one read per 1,000 index entries), and the
oldest row comes from the (state, enqueued_at) index, so a tick reads one document. A row with no
recognised ``vendor_hold.reason`` counts as ``unknown``. No identity leaves this function.

### `provider_stage(client, namespace, now)`

Capped stock and oldest age of each provider-STT stage state, from the (state, enqueued_at) index.

The timeliness alarm leaves ``provider_pending`` out by design (allowance holds park units there
for a day), so this is the stage's only stock signal. One count and one head read per state.

## Internal functions

### `_where(query, field, op, value)`

### `_replica_key(namespace)`
