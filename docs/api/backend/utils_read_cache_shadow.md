# `utils.read_cache_shadow`

<small>`utils/read_cache_shadow.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/read_cache_shadow.py)</small>

Sample cache hits without waiting for, publishing, or logging fresh values.

**`SHADOW`** = `reuse_or_create(Counter, 'omi_read_cache_shadow_total', 'Sampled read-cache agreement; episode_members compares keys onl`

**`READ_TIMEOUT_SECONDS`** = `5.0`


## class `ShadowSkipped(Exception)`

A bounded shadow read cannot produce a complete comparable value.

## Functions

### `compare_hit(cache, cached, fetch, *, sample = None)`

Nonblocking admission; fetch(timeout) must bound RPCs and bypass all caches.

The dedicated executor admits at most two outstanding comparisons per process
and has no queue. Sampling and telemetry failures never escape to the reader.
Callers pass private cache snapshots; returned responses are deep copies.

## Internal functions

### `_canonical(cache, value)`

### `_record(cache, result)`
