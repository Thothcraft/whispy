# `routers.listen.realtime_demand`

<small>`routers/listen/realtime_demand.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/realtime_demand.py)</small>

How much of a live session anyone could actually watch in real time.

Clients report ``{"type": "client_state", "foreground": bool, "transcript_visible": bool}``
whenever either changes. The server splits the session's wall time into four buckets:

- ``visible``: the live transcript was on screen;
- ``foreground``: the app was in front, but the transcript was not;
- ``background``: the app was not in front (a wearable in a pocket);
- ``unreported``: the client never sent a state, e.g. builds that predate this message.

This is the measurement behind routing background capture off real-time vendor
streams. It never changes routing itself, holds no audio or text, and keeps O(1) state.

**`REALTIME_DEMAND_BUCKETS`** = `('visible', 'foreground', 'background', 'unreported')`

**`MAX_STATE_REPORTS`** = `2000`


## class `RealtimeDemandTracker`

Decorators: `dataclass`

- **`clock`** = `Callable[[], float]`
- **`started_at`** = `float`
- **`_state`** = `str | None`
- **`_since`** = `float`
- **`_seconds`** = `dict[str, float]`
- **`reports`** = `int`

### `__post_init__(self) -> None`

### `reported(self) -> bool`

`@property`

### `observe(self, payload: Mapping[str, Any]) -> bool`

Apply one client_state message. Returns False when it is malformed or over budget.

### `totals(self) -> dict[str, float]`

Seconds per bucket up to now. Safe to call repeatedly.

## Internal functions

### `_bucket(foreground: bool, visible: bool) -> str`
