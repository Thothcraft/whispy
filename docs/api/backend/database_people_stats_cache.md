# `database.people_stats_cache`

<small>`database/people_stats_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/people_stats_cache.py)</small>

Bounded Redis cache for the People-stats aggregate map.

``GET /v1/users/people?include_stats=true`` aggregates the newest
conversations on every call. This module caches only that person_id -> stats
map — never Person rows or signed URLs, which stay authoritative reads. A
per-uid generation token namespaces every entry key, so a writer-side bump
retires all outstanding entries at once instead of tracking each key. Entries
carry a short TTL; the generation outlives them. Every read/write is
fail-open: a Redis outage degrades to the uncached scan, never a 500.

The cache uses its own client with bounded socket I/O. The shared
``redis_db.r`` has no socket timeout, and the invalidation runs on
conversation write paths after Firestore has committed, so a stalled Redis
must cost those writers a fraction of a second, not block them.

**`PEOPLE_STATS_CACHE_SCHEMA_VERSION`** = `1`

**`PEOPLE_STATS_ENTRY_TTL_SECONDS`** = `60`

**`PEOPLE_STATS_GENERATION_TTL_SECONDS`** = `86400`

**`PEOPLE_STATS_MAX_ENTRY_BYTES`** = `262144`

**`PEOPLE_STATS_REDIS_TIMEOUT_SECONDS`** = `0.25`


## Functions

### `current_generation(uid: str) -> Optional[str]`

Fetch-or-create the uid's stats generation; ``None`` disables cache for this call.

### `read_people_stats_cache(uid: str, generation: Optional[str], scan_cap: int) -> Optional[Dict[str, Dict[str, Any]]]`

Decoded stats map for the current generation; ``None`` on miss or any invalid payload.

### `write_people_stats_cache(uid: str, generation: Optional[str], scan_cap: int, stats: Dict[str, Dict[str, Any]]) -> None`

Best-effort store of one aggregate map under the given generation.

### `invalidate_people_stats_cache(uid: str) -> None`

Bump the uid's generation so every outstanding stats entry becomes unreachable.

## Internal functions

### `_redis() -> Any`

The shared Redis deployment, reached through a client whose socket I/O is bounded.

### `_record_uncached() -> None`

### `_entry_key(path: str) -> str`

### `_generation_key(uid: str) -> str`

### `_entry_path(uid: str, generation: str, scan_cap: int) -> str`

### `_restore_stats(raw_stats: Any) -> Optional[Dict[str, Dict[str, Any]]]`
