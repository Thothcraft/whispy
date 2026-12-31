# `utils.pusher_playback_coordinator`

<small>`utils/pusher_playback_coordinator.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_playback_coordinator.py)</small>

One bounded process owner for optional playback discovery, never audio PCM.

**`MAX_CONVERSATIONS`** = `128`

**`MAX_PATHS`** = `2048`

**`WORKERS`** = `2`


## class `Refresh`

Decorators: `dataclass`

- **`uid`** = `str`
- **`cid`** = `str`
- **`paths`** = `tuple[str, ...]`
- **`closing`** = `bool`
- **`callback`** = `Callable[[str, bool | None], None] | None`
- **`observed_update_time`** = `Any`

## class `PlaybackCoordinator`

### `__init__(self)`

### `submit(self, uid, cid, paths, closing, callback, *, observed_update_time = None)`

### `async wait_owner(self, uid)`

**Internal methods**

### `_start(self)`

### `_done(self, task)`

### `async _work(self, key)`

## Functions

### `coordinator()`
