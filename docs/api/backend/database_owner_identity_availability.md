# `database.owner_identity_availability`

<small>`database/owner_identity_availability.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/owner_identity_availability.py)</small>

Durable, idempotent observations of the latest committed identity revision.

A bounded shard counter and a row-local digest commit atomically. These are
revision observations, not a census, unique-recording counts or accuracy.

**`SHARDS`** = `16`

**`FIELD`** = `'owner_identity_observation_sha256'`


## Functions

### `collection(client)`

### `observe(uid, conversation_id, *, client = None)`

Called after canonical persistence. Re-read current authority; never the caller's snapshot.

### `observe_safely(uid, conversation_id)`

### `refresh(now, *, client = None)`
