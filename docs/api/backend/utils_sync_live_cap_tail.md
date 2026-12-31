# `utils.sync.live_cap_tail`

<small>`utils/sync/live_cap_tail.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_cap_tail.py)</small>

Bounded grace for tiny transition tails; capture boundary checks stay in the sink.

**`TINY_SECONDS`** = `0.25`

**`GRACE_SECONDS`** = `1.0`


## class `TailGrace`

### `__init__(self) -> None`

### `appended(self, key: tuple) -> None`

### `queued(self, key: tuple) -> None`

### `expired(self) -> bool`

### `ready(self, key: tuple, seconds: float, bound: float, *, force: bool, final: bool) -> bool`
