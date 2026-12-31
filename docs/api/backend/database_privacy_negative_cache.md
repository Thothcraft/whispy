# `database.privacy_negative_cache`

<small>`database/privacy_negative_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/privacy_negative_cache.py)</small>

Negative decision hints, revalidated against durable authority on EVERY use.

Redis invalidation alone cannot authorize privacy-sensitive work: both writer
invalidations can fail while a reader still reaches Redis. The Firestore token
and server revision close that gap (infracost ruling 93d4a1, 2026-11-02).

Lever ``privacy_ttl60`` retains a 60s upper bound from the start of the live
read. Every ALLOW reuse also requires a fresh durable token/server revision and
generation match; elapsed time alone never authorizes reuse.

## Functions

### `decide(family, uid, client, variant, live, cache_family, *, blocked = (), reuse_allowed = lambda: True)`

Return live authority in shadow mode; candidate faults cannot change it.

## Internal functions

### `_certificate(family, uid, client)`

### `_safe_certificate(family, uid, client, evidence)`

### `_certified(value, certificate)`

### `_envelope(clear, certificate, reuse_allowed, evidence, observed_at)`

### `_cache_age(value)`

### `_candidate(family, uid, client, variant, live, cache_family, *, shadow, reuse_allowed, evidence = None)`

### `_ttl_key(family, uid, client, variant)`

### `_ttl_candidate(family, uid, client, variant, live, reuse_allowed, *, evidence)`

Reuse only a token-certified clear, for at most 60s after its live read started.

### `_run(family, uid, live, blocked)`

### `_shadow(family, uid, client, variant, live, cache_family, reason, blocked, reuse_allowed, ttl_on = False, live_evidence = None)`
