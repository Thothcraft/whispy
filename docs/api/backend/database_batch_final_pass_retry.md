# `database.batch_final_pass_retry`

<small>`database/batch_final_pass_retry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_final_pass_retry.py)</small>

Dedicated, content-free speaker-pass obligations; Cloud Tasks are only wakes.

**`MAX_ATTEMPTS`** = `4`

**`LEASE_SECONDS`** = `900`

**`DIRECT_LEASE_SECONDS`** = `3600`

**`REPAIR_SECONDS`** = `120`

**`COUNTER_SHARDS`** = `16`


## class `FinalPassRetries`

### `__init__(self, client = None)`

### `enqueue(self, uid, conversation_id, scope_key, dispatch, *, now)`

### `start_direct(self, uid, conversation_id, scope_key, dispatch, *, now)`

### `claim(self, key, token, *, now)`

### `settle(self, key, claim, outcome, *, now)`

### `take_terminal(self, key, token)`

### `terminal_counts(self)`

### `due(self, *, now, limit = 100)`

### `repair(self, key, token, *, now, wake_exists = False)`

**Internal methods**

### `_client(self)`

### `_collection(self)`

### `_mutate(self, key, operation)`

### `_counter_collection(self)`

## Functions

### `backoff(attempt)`

### `obligation_key(uid, conversation_id, scope_key)`

### `terminal_plan(old, counts, token)`

One atomic receipt/counter plan; no process-local metric side effects.

### `claim_plan(old, token, *, now, direct = False)`
