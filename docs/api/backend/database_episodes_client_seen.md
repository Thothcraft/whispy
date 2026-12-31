# `database.episodes_client_seen`

<small>`database/episodes_client_seen.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/episodes_client_seen.py)</small>

Redis marker for the episodes client capability (``utils/episodes/client_gate.py``).

``episodes:client_seen:{uid}`` exists while the user's app has called a
``/v1/episodes`` route within the marker TTL. Uses the shared ``redis_db``
connection, looked up at call time.

## Functions

### `has_client_seen(uid: str) -> bool`

True while the marker exists. Fails closed: a Redis fault reads as "no capable client".

### `get_client_seen_ttl(uid: str) -> Optional[int]`

Seconds left on the marker; None when absent or unreadable.

### `set_client_seen(uid: str, ttl: int) -> bool`

Writes (or refreshes) the marker. Never raises; False when the write did not land.

## Internal functions

### `_key(uid: str) -> str`
