# `utils.batch_pipeline.record_producer_proof`

<small>`utils/batch_pipeline/record_producer_proof.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_producer_proof.py)</small>

Read-only pod/abandon proof plus opt-in server-observed token leases.

**`NAMESPACE`** = `'prod-omi-backend'`


## Functions

### `load_pusher_pod_proof(path, captured_at)`

### `parse_pusher_pod_proof(payload, captured_at)`

Shared file/API parser; callers never need to persist cluster inventory.

### `producer_tokens_dead(tokens, proof, *, producers_stopped = False, uid = None, row = None, job = None, lease_shadow = False)`

### `leases_would_release(tokens, proof, *, uid = None, row = None, job = None, producers_stopped = False)`

Content-free shadow diagnostic; never grants write authority.

## Internal functions

### `_timestamp(value)`
