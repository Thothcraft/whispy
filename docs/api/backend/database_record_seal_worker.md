# `database.record_seal_worker`

<small>`database/record_seal_worker.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_seal_worker.py)</small>

Seal discovery hints and expiring metadata claims; no seal authority here.

**`CLAIM_SECONDS`** = `360`

**`BACKOFF_SECONDS`** = `3600`

**`PAGE_SIZE`** = `64`

**`ROW_FIELDS`** = `('status', 'finished_at', 'record_audio_closed', 'record_audio_partial', 'record_lane_owner')`


## Functions

### `pending_page(client, namespace, *, horizon, after = None, limit = PAGE_SIZE)`

`@read_origin('job:record_seal_worker:pending_page')`

Stable oldest-finish keyset; never scan the closed conversation history.

### `conversation_ref(client, job)`

### `is_debt(row)`

### `ready(claim, now)`

### `acquire(client, namespace, job_id, *, clock = time.time)`

Recheck both documents before a walk. The token fences stale release.

### `release(client, namespace, claim, *, clock = time.time)`

Persist backoff even for failed/ambiguous attempts; leave proof to sweeper.
