# `utils.sync.playback_metadata`

<small>`utils/sync/playback_metadata.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/playback_metadata.py)</small>

Bound metadata repair to one playback open; never build audio in the drain.

**`OPEN_TIMEOUT_SECONDS`** = `8.0`

**`MAX_ACTIVE`** = `2`

**`MAX_USER_ACTIVE`** = `1`

**`ATTEMPT_WINDOW_SECONDS`** = `60.0`

**`MAX_USER_ATTEMPTS`** = `4`

**`MAX_PROCESS_ATTEMPTS`** = `32`

**`COOLDOWN_SECONDS`** = `30.0`

**`MAX_HISTORY`** = `1024`


## class `MetadataPending(TimeoutError)`

### `__init__(self, reason: str)`

## class `DemandCoordinator`

Bound single-flight, retries and negative history across request threads.

### `__init__(self)`

### `get(self, uid: str, cid: str) -> Future`

### `complete(self, key: tuple[str, str], future: Future) -> None`

## Functions

### `refresh_on_open(uid: str, cid: str)`

Request budget bounds the wait; two workers/zero queue bound late work.

## Internal functions

### `_refresh(uid: str, cid: str)`

### `_refresh_safely(uid: str, cid: str)`
