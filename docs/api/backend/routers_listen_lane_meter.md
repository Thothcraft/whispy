# `routers.listen.lane_meter`

<small>`routers/listen/lane_meter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/lane_meter.py)</small>

Wall time belongs to the adopted serving lane, including flag-off controls.

## class `LiveLaneMeter`

### `__init__(self, clock: Callable[[], float] = time.monotonic)`

### `flush(self, *, reason: str | None = None) -> None`

### `transition(self, provider: str, *, reason: str = 'baseline') -> None`

### `close(self) -> None`
