# `database.action_item_versions`

<small>`database/action_item_versions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_item_versions.py)</small>

Redis generations and writer tickets for Developer action-item pages.

SDK installation lives in action_item_write_fence, keeping response-cache
imports independent of the Firestore SDK classes.
A random version cannot alias a cached page after expiry/eviction. Overlapping
writers keep the version busy until all have completed. Uncertain Redis replies
poison caching instead of publishing an unfenced version. Never stores task data.

**`VERSION_TTL`** = `7 * 86400`

**`BUSY`** = `'!busy'`

**`_READ`** = `"\nif redis.call('EXISTS', KEYS[2]) == 1 then return '!busy' end\nlocal version = redis.call('GET', KEYS[1])\nif not ver`

**`_BEGIN`** = `"\nredis.call('SET', KEYS[1], '!busy')\nif redis.call('HGET', KEYS[2], 'poison') then return 0 end\nredis.call('HSET', K`

**`_END`** = `"\nredis.call('SET', KEYS[1], '!busy')\nif not redis.call('HGET', KEYS[2], ARGV[1]) or ARGV[2] ~= '1' then\n    redis.ca`


## Functions

### `version(uid: str) -> str | None`

### `begin(uid: str) -> tuple[str, bool]`

### `finish(uid: str, ticket: tuple[str, bool]) -> None`

## Internal functions

### `_redis() -> Any`

`@functools.lru_cache(maxsize=1)`

### `_key(uid: str) -> str`

### `_unavailable() -> None`
