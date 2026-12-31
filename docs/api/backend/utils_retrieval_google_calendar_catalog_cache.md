# `utils.retrieval.google_calendar_catalog_cache`

<small>`utils/retrieval/google_calendar_catalog_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/google_calendar_catalog_cache.py)</small>

Bounded discovery metadata cache; never caches grants, selections or events.

Event reads still load current preferences and call Google for selected events.
Keying by owner, credential digest and selection digest prevents reuse across
accounts, refreshed/reconnected grants and saved scope changes in any worker.

**`CATALOG_TTL_SECONDS`** = `30`

**`MAX_CACHED_CALENDARS`** = `20000`


## Functions

### `cache_key(uid: str, access_token: str, selections: dict) -> Key`

### `get(key: Key) -> Catalog | None`

### `put(key: Key, primary: str, readable: frozenset[str]) -> None`

### `invalidate(uid: str) -> None`
