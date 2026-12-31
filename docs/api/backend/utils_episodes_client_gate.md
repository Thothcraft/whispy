# `utils.episodes.client_gate`

<small>`utils/episodes/client_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/client_gate.py)</small>

Inferred client capability: episode work runs only for users whose app can show it.

An app that supports episodes calls ``/v1/episodes/live`` at startup and polls
it while a live surface is on screen. Old mobile builds, the desktop app and web
never call any ``/v1/episodes`` route. So every episodes API call by an admitted
uid leaves a sticky Redis marker (``episodes:client_seen:{uid}``, TTL
``CLIENT_SEEN_TTL_SECONDS``), and listen and the finalizer spend money only when
both ``episodes_enabled_for(uid)`` and the marker hold.

The marker is rewritten at most once per ``CLIENT_SEEN_REFRESH_SECONDS`` per
uid: an in-process memo skips Redis entirely between refreshes, and on a memo
miss the marker's remaining TTL shows whether another replica already refreshed
it this hour. Reads fail closed (no marker, no spend); writes never raise.

**`_MEMO_MAX`** = `50000`

**`SEEN_CACHE_SECONDS`** = `120`


## Functions

### `note_client_seen(uid: str, *, now: Optional[float] = None) -> bool`

Records that ``uid``'s app reached the episodes API. Returns True only when it wrote.

### `client_seen(uid: str) -> bool`

True when ``uid``'s app called the episodes API within the marker TTL. Blocking (Redis).

### `client_seen_cached(uid: str, *, now: Optional[float] = None) -> bool`

``client_seen`` behind a short per-process cache. Blocking (Redis) on a miss.

### `occasion_mode(uid: str, source: object = 'omi') -> bool`

Occasion conversations (config/occasion_conversations.py) for this user's session from ``source``.

Blocking (Redis), fails closed. The capability marker is per user, so the source check keeps a
cohort user's desktop capture on today's boundaries.

### `episode_work_enabled(uid: str) -> bool`

Admission and a capable client. Blocking (Redis): call from a worker thread.

### `reset_for_tests() -> None`

## Internal functions

### `_claim(uid: str, wall: float) -> bool`

True when this process should consider a refresh now; records the attempt.

### `_release(uid: str) -> None`
