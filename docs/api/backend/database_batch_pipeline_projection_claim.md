# `database.batch_pipeline_projection_claim`

<small>`database/batch_pipeline_projection_claim.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection_claim.py)</small>

Advisory owner coalescing; Firestore receipts remain the write authority.

**`LEASE_SECONDS`** = `300`

**`REDIS_TIMEOUT_SECONDS`** = `1.0`

**`_RELEASE_LUA`** = `"\nif redis.call('get', KEYS[1]) == ARGV[1] then\n    return redis.call('del', KEYS[1])\nend\nreturn 0\n"`


## Functions

### `projection_claim_held(namespace: str, hashed_owner: str) -> bool`

Non-acquiring admission hint; outages must never suppress a wakeup.

### `projection_claim(namespace: str, hashed_owner: str, *, monotonic: Callable[[], float] = time.monotonic)`

`@contextmanager`

## Internal functions

### `_redis_client()`

`@lru_cache(maxsize=1)`
