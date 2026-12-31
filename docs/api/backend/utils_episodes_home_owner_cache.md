# `utils.episodes.home_owner_cache`

<small>`utils/episodes/home_owner_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/home_owner_cache.py)</small>

Thirty-second metadata cache for acknowledged Home lists only.

Firestore remains authoritative. Never cache speech-derived content, refresh on
hits, or use this answer for pending-work, detail, membership writes or leases.

**`TTL_SECONDS`** = `30`

**`_FIELDS`** = `('id', 'status', 'conversation_ids', 'started_at', 'last_activity_at')`

**`LOOKUPS`** = `Counter('omi_home_live_owner_lookups_total', 'Eligible acknowledged Home-list owner lookups by serving source; no user l`


## Functions

### `read(uid: str, fetch: Callable[[], dict | None], *, enabled: bool = True) -> dict | None`

## Internal functions

### `_redis()`

Bounded client (0.1 s connect and read): a stall fails open to Firestore, never hangs the Home request.

### `_redis_error(error: Exception) -> None`
