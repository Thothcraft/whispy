# `utils.conversations.v3.client_capability`

<small>`utils/conversations/v3/client_capability.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/client_capability.py)</small>

Which owners have a v3-capable app: required for v3 admission at stages ``beta`` and ``all``.

Only app builds that render recording-derived conversations call ``GET /v1/conversations/live``, on any
release channel. Older builds never do: they show the raw recording a capture ends with as a blank
card that 404s. So admission needs one of the owner's apps to have made that call within
``TTL_SECONDS``; owners with only older builds keep legacy intake until they update.

This is a separate marker from the episodes client-seen marker, which also switches on episode work.
Reads fail closed (no marker: legacy intake); writes never raise.

**`TTL_SECONDS`** = `14 * 24 * 60 * 60`

**`REFRESH_SECONDS`** = `60 * 60`

**`READ_CACHE_SECONDS`** = `120`

**`_MAX_ENTRIES`** = `50000`


## Functions

### `note_capable(uid: str, *, now: Optional[float] = None) -> None`

Records that ``uid``'s app reached the v3 live route. Never raises.

### `capable_cached(uid: str, *, now: Optional[float] = None) -> bool`

True while ``uid`` has a v3-capable app, behind a short per-process cache. Blocking (Redis) on a miss.

### `reset_for_tests() -> None`

## Internal functions

### `_key(uid: str) -> str`

### `_bounded_put(cache: dict, uid: str, value) -> None`
