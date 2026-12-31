# `database.ladder_v1`

<small>`database/ladder_v1.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/ladder_v1.py)</small>

Per-UID daily request counts shared by MCP and developer API keys.

The counter is one Redis key per uid per UTC date. INCR and EXPIREAT run in
the same Lua call as the API-key rate limiter, so a hot poller does not take a
Firestore transaction. A request already at the cap does not increment.
Redis errors propagate; the admission caller maps them to a retryable 503.

**`_KEY_PREFIX`** = `'ladder_v1:api_daily'`

**`_RESERVE_LUA`** = `r.register_script("\nlocal key = KEYS[1]\nlocal cap = tonumber(ARGV[1])\nlocal expire_at = tonumber(ARGV[2])\nlocal curr`


## Functions

### `reserve_daily_request(uid: str, cap: int, *, now: datetime | None = None, redis_client: Any = None) -> dict`

### `daily_cap_reached(uid: str, cap: int, *, now: datetime | None = None, redis_client: Any = None) -> bool`

Presentation-only read: never reserve requests from a storefront visit.

## Internal functions

### `_as_int(raw: Any) -> int`

### `_window(now: datetime | None) -> tuple[datetime, int]`

### `_key(uid: str, now: datetime) -> str`

### `_state(used: int, cap: int, *, allowed: bool) -> str`
