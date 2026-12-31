# `database.fsr_read_cache`

<small>`database/fsr_read_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/fsr_read_cache.py)</small>

Default-off serving caches with request lifetime and writer generation fences.

Redis is an optimization only. A writer token is deliberately not expired: a
crashed writer sacrifices cache hits for that user rather than reopening an
entitlement or usage race. TTL caps bound staleness even when both invalidations fail.

**`_CACHE_TTLS`** = `{'deletion_marker_cache': ('FSR_DELETION_NEGATIVE_TTL_SECONDS', 30), 'legal_hold_fence_cache': ('FSR_LEGAL_HOLD_NEGATIVE`

**`_READ`** = `"\nif redis.call('SCARD', KEYS[2]) > 0 then return {} end\nredis.call('SET', KEYS[1], ARGV[1], 'NX', 'EX', ARGV[2])\nloc`

**`_PUBLISH`** = `"\nif redis.call('SCARD', KEYS[2]) == 0 and redis.call('GET', KEYS[1]) == ARGV[1] then\n    local now = redis.call('TIME`

**`_BEGIN`** = `"\nredis.call('SADD', KEYS[2], ARGV[1])\nredis.call('SET', KEYS[1], ARGV[1], 'EX', ARGV[2])\nreturn 1\n"`

**`_END`** = `"\nredis.call('SET', KEYS[1], ARGV[2], 'EX', ARGV[3])\nredis.call('SREM', KEYS[2], ARGV[1])\nreturn 1\n"`


## class `RequestReads`

Decorators: `dataclass`

- **`values`** = `dict`
- **`lock`** = `Any`
- **`closed`** = `bool`

## Functions

### `async request_read_scope()`

Async FastAPI dependency: children in the sync pool share this holder.

### `fresh_reads()`

`@contextmanager`

Purchases and payment recovery must always consult durable state.

### `fresh_cache_reads(uid, *families)`

`@contextmanager`

Fresh entitlements for client payment refreshes, retaining request dedupe.

### `fresh_reader(fn)`

### `memo(uid, key, fetch)`

### `user_snapshot(uid, client, fields = None)`

### `plane_id(client)`

### `forget_request_reads(uid)`

Drop this request's memoized reads after a durable write.

Request dedupe has no Redis generation of its own. Writers of a document
that ``memo`` may have already returned call this so a later read in the
same request sees the write. No request scope is a no-op.

### `ttl(name, default)`

### `cached_read(family, uid, variant, fetch, *, seconds = 60, cacheable = lambda value: True, validate = lambda value: True, shadow = False, on_hit = None)`

CAS publication prevents a read started before a write from repopulating.

### `writing(family, uid)`

`@contextmanager`

Invalidate both sides of a durable write, including same-request reads.

The generation fence runs regardless of this writer's lever: readers on other revisions or cohorts may
already be caching this UID, so only cache reads are cohort-gated.

### `cache_writer(family)`

### `serving_config_key()`

### `serving_config(name, fetch, *, identity = None)`

## Internal functions

### `_forget(uid)`

### `_redis()`

`@lru_cache(maxsize=1)`

### `_failure(family, operation)`

### `_event(family, result)`

### `_generation_ttl(family)`

### `_root(family, uid)`

### `_decode(value)`

### `_json_default(value)`

### `_json_hook(value)`
