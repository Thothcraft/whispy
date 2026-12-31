# `database.staged_promote_cache`

<small>`database/staged_promote_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/staged_promote_cache.py)</small>

Write-invalidated negative cache of the complete staged compatibility projection.

Only an empty marker is stored, never rows or response content. The route still
reads its account-generation fence on every poll. Writers keep a non-cacheable
fence until every overlapping mutation and compatibility invalidation completes.

**`TTL_SECONDS`** = `3600`

**`VERSION_TTL_SECONDS`** = `7 * 86400`

**`OPERATIONS`** = `Counter('omi_staged_promote_empty_cache_total', 'Staged promote negative-cache operations by bounded outcome', ['outcome`

**`BUSY`** = `'!busy'`

**`_READ_VERSION`** = `"\nif redis.call('EXISTS', KEYS[2]) == 1 then return '!busy' end\nlocal version = redis.call('GET', KEYS[1])\nif not ver`

**`_BEGIN_WRITE`** = `"\nredis.call('SET', KEYS[1], '!busy')\nif redis.call('HGET', KEYS[2], 'poison') then return 0 end\nredis.call('HSET', K`

**`_END_WRITE`** = `"\nredis.call('SET', KEYS[1], '!busy')\nlocal tracked = redis.call('HGET', KEYS[2], ARGV[1])\nif not tracked or ARGV[2] `


## Functions

### `compatibility_version_key(uid: str) -> str`

### `rotate_compatibility_version(uid: str, *, client = None) -> bool`

### `invalidate_around_write(fn, *, invalidate_dependency = rotate_compatibility_version)`

### `invalidate(uid: str) -> None`

### `load_projection(uid: str, generation: int, loader) -> list[dict]`

## Internal functions

### `_redis()`

`@functools.lru_cache(maxsize=1)`

### `_version_key(uid: str) -> str`

### `_unavailable(outcome: str) -> None`

### `_begin(uid: str) -> tuple[str, bool]`

### `_finish(uid: str, token: str, confirmed: bool) -> None`
