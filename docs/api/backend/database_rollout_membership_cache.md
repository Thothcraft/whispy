# `database.rollout_membership_cache`

<small>`database/rollout_membership_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/rollout_membership_cache.py)</small>

Share membership observations without extending the existing sixty-second lease.

**`TTL_SECONDS`** = `60`

**`MAX_ENTRY_BYTES`** = `64 * 1024`

**`_READ`** = `"\nlocal now = redis.call('TIME')\nreturn {redis.call('GET', KEYS[1]) or '', now[1] * 1000 + math.floor(now[2] / 1000)}\`

**`_PUBLISH`** = `"\nlocal now = redis.call('TIME')\nlocal remaining = tonumber(ARGV[2]) - (now[1] * 1000 + math.floor(now[2] / 1000))\nif`


## class `MembershipObservation(dict)`

A dict whose local lease ends at the original shared observation deadline.

### `__init__(self, value, deadline)`

## Functions

### `enabled()`

### `read_memberships_cached(uid, client, fetch)`

## Internal functions

### `_redis()`

`@lru_cache(maxsize=1)`

### `_cipher(secret)`

`@lru_cache(maxsize=2)`

### `_valid(value)`

### `_fallback()`
