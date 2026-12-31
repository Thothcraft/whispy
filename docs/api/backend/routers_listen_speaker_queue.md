# `routers.listen.speaker_queue`

<small>`routers/listen/speaker_queue.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/speaker_queue.py)</small>

Bounded FIFO speaker work, with a tail only for proven rejectors.

**`MAX_QUEUED_SEGMENTS`** = `100`


## class `SpeakerMatchQueue(asyncio.Queue[dict[str, Any]])`

Keep ordinary provider updates separate and in arrival order.

Generation is captured at enqueue so old work cannot match after a rollover.
Only a proven rejector collapses into one pending entry behind ordinary work.
Per-voice serialization and the task ceiling remain the matcher's concern.

- **`_queue`** = `deque[dict[str, Any]]`
- **`_unfinished_tasks`** = `int`
- **`_putters`** = `deque[asyncio.Future[None]]`

### `__init__(self, *, generation: Callable[[], int], rejector: Callable[[int], bool] = lambda _: False) -> None`

### `put_nowait(self, item: dict[str, Any]) -> None`

**Internal methods**

### `_is_rejector(self, work: dict[str, Any]) -> bool`

### `_key(work: dict[str, Any]) -> tuple[Any, ...]`

`@staticmethod`

### `_ranges(work: dict[str, Any]) -> list[tuple[float, float]]`

`@staticmethod`

### `_merge(self, pending: dict[str, Any], latest: dict[str, Any]) -> None`

### `_normalize(self) -> None`

### `_get(self) -> dict[str, Any]`

## Functions

### `pending_audio_ranges(segment: dict[str, Any], pending: list[tuple[float, float]], buffer_start: float, buffer_end: float) -> list[tuple[float, float]]`

Clamp and union queued timing metadata without pooling ordinary updates.

### `subtract_audio_ranges(ranges: list[tuple[float, float]], used: list[tuple[float, float]]) -> list[tuple[float, float]]`

Retain only unconsumed speech intervals, preserving gaps and partial clips.
