# `database.batch_pipeline_shadow`

<small>`database/batch_pipeline_shadow.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_shadow.py)</small>

Best-effort rendezvous, never a queue. All writes are shadow control/outcomes.

Four offers share the existing four-node fleet. No ordinary scheduler, content
ledger, owner ring, user quota, projection receipt or legacy lock is mutated.

**`MAX_OFFERS`** = `4`

**`BUSY_HOLD_SCAN_LIMIT`** = `500`

**`RECORD_PENDING_BUSY_SECONDS`** = `120.0`

**`OFFER_SECONDS`** = `6`

**`STAGING_SECONDS`** = `120`


## class `ShadowStore`

### `__init__(self, store, *, clock = time.time, busy = None)`

### `finish(self, segment, outcome, *, speech = 0.0, vad = 'unknown', recognizers = None, projection_status = None)`

### `offer(self, worker, *, close = False)`

Refresh one idle offer, or revoke it immediately for ordinary work.

### `reserve(self, uid, content_id, class_name)`

### `ready(self, reservation, item, language, *, projection_context = None)`

### `projection_input(self, segment)`

Use the intake reservation once, even across an hour rollover.

### `take(self, worker)`

### `paid(self, segment, provider)`

Each provider is reserved once, across replicas/retries and hour rollover.

### `handoff(self, segment, evidence)`

### `start_recovery(self, segment)`

### `recovery_transport_failed(self, segment)`

### `reap(self)`

**Internal methods**

### `_busy(self)`

### `_run(self, operation, body)`

### `_finish(self, tx, segment, outcome, *, speech = 0.0, vad = 'unknown', recognizers = None, projection_status = None)`

## Functions

### `identity(uid, content_id)`

### `pool_busy(client, namespace, *, now = None)`

Yield to runnable ordinary work, rather than durable parked obligations.

A future retry, expired lease or old recording placeholder cannot occupy a
GPU now. Use the scheduler's existing state/time indexes; no age-based
exclusion of due retries. Local GPU/normal-flight checks remain mandatory.

### `stale_jobs(client, namespace, before)`

## Internal functions

### `_has_dispatchable(rows)`
