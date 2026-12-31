# `database.privacy_ttl_cache`

<small>`database/privacy_ttl_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/privacy_ttl_cache.py)</small>

Process-local privacy decision reuse, bounded at 60 seconds.

The 60s bound limits cache lifetime; it never certifies authorization. ALLOW
callers must validate the cached durable token/server revision AND generation
against a fresh authority read before reuse. Uncertified,
legacy or mismatched entries fall through to live authority reads.

- entries expire 60s after the authoritative read STARTED;
- this generic LRU does not certify values: privacy_negative_cache and
  batch_pipeline_privacy own per-use certification;
- blocked, deleted and unavailable outcomes are not stored by those callers.

Runtime kill switch (no deploy needed): the data-plane document
``ops_kill_switches/privacy_decision_cache`` with ``disabled: true`` turns every
cache in this module off within ``KILL_POLL_SECONDS`` in every process. The
document is polled at most once per process per poll interval; an unreadable
switch counts as disabled (fail closed to live reads).

**`MAX_SECONDS`** = `60.0`

**`_MAX_ENTRIES`** = `50000`

**`_MISSING`** = `object()`

**`KILL_COLLECTION`** = `'ops_kill_switches'`

**`KILL_DOCUMENT`** = `'privacy_decision_cache'`

**`KILL_POLL_SECONDS`** = `30.0`

**`DECISIONS`** = `BoundedTTLCache()`


## class `BoundedTTLCache`

Thread-safe LRU of (expires_at, value); expired entries are never returned.

### `__init__(self, max_entries: int = _MAX_ENTRIES, clock: Callable[[], float] = time.monotonic)`

### `get(self, key: Hashable) -> tuple[Any, float | None]`

Return (value, age_seconds) or (_MISSING, None).

### `put(self, key: Hashable, value: Any, *, started: float) -> bool`

Store a value whose authoritative read started at ``started``.

### `forget(self, key: Hashable) -> None`

### `clear(self) -> None`

### `__len__(self) -> int`

## Functions

### `ttl_seconds() -> float`

The reuse window. Fixed by ruling; deliberately not configurable upward.

### `disabled() -> bool`

True when the runtime kill switch is set or cannot be read (fail closed).

### `enabled(lever: str, uid: str) -> bool`

Lever on for this uid AND the runtime kill switch is clear.

### `is_missing(value: Any) -> bool`

### `reset_for_tests() -> None`

## Internal functions

### `_read_kill_flag() -> bool`
