# `database.proactivity_redis`

<small>`database/proactivity_redis.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/proactivity_redis.py)</small>

Lazy v2 Redis connection, independent of legacy cache/reservation evidence.

## Functions

### `get_client() -> Any`

Use v2 bindings when present; otherwise reuse the host's normal Redis.

Explicit v2 hosts never inherit the normal store's password or port. Reading
settings at the call boundary keeps imports free of new clients or I/O.

### `set_mentor_sent_at(uid: str, *, app_id: str, ts: int, ttl: int) -> None`

## Internal functions

### `_client(host: str, port: int, password: str | None) -> Any`

`@lru_cache(maxsize=1)`
