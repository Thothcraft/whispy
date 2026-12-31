# `database.conversations_v3_leases`

<small>`database/conversations_v3_leases.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversations_v3_leases.py)</small>

Renewable token leases shared by builder and foreground/background writers.

**`LEASE_SECONDS`** = `240`


## Functions

### `lease_ref(client, uid, key)`

### `acquire(uid, key, *, now = None, firestore_client = None)`

### `release(uid, key, token, *, firestore_client = None)`

### `held(uid, key, *, now = None, firestore_client = None)`

True while some writer holds this lease (read only).

### `renew(uid, key, token, *, firestore_client = None)`

### `keepalive(uid, key, token, *, firestore_client = None, max_seconds: int | None = 900)`

`@contextmanager`

Own and join the heartbeat of a synchronous writer.
