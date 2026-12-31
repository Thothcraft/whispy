# `database.api_key_cache`

<small>`database/api_key_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/api_key_cache.py)</small>

Revocation fences for long-lived Developer and MCP bearer keys.

Revoke confirms a permanent deny marker before purging positive caches, then
the caller deletes the authoritative key and its grant. Marker failure leaves
Firestore untouched; purge failure leaves the marker in place and reports 503.
Neither failure is rolled back: retries can safely complete the deletion.

Markers have no TTL because these credentials and a paused pre-delete reader
have no bounded lifetime. Every authentication checks before and after reading
or filling. An unreadable marker disables positive-cache reads and fills for
that authentication; only a fresh authoritative Firestore lookup can credit it.
The Lua fill shares Redis's ordering with marker SET, so no fill can resurrect
a positive entry after the fence.

**`_FILL_IF_ACTIVE`** = `"\nif redis.call('EXISTS', KEYS[1]) == 1 then return 0 end\nfor i = 2, #KEYS do\n    redis.call('SET', KEYS[i], ARGV[i],`


## Functions

### `is_revoked(kind: str, hashed_key: str) -> Optional[bool]`

Return revoked/active, or None when auth must bypass the positive cache.

### `mark_revoked(client: Any, kind: str, hashed_key: str) -> None`

Require an acknowledged permanent marker before any destructive step.

### `fill_if_active(client: Any, kind: str, hashed_key: str, entries: Sequence[tuple[str, str]], ttl: int) -> bool`

Atomically check the marker and write all positive cache entries.

### `read_context(client: Any, kind: str, hashed_key: str) -> ApiKeyCacheReadResult`

Read current/legacy positive entries, checking the fence before use.

## Internal functions

### `_redis() -> Any`

Lazy client accessor — the sanctioned monkeypatch seam for hermetic tests.

### `_marker_key(kind: str, hashed_key: str) -> str`

### `_read_marker(client: Any, kind: str, hashed_key: str) -> Optional[bool]`
