# `utils.stt.send_queue`

<small>`utils/stt/send_queue.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/send_queue.py)</small>

Bounded provider queue with replay-only back-pressure; normal sends stay synchronous.

**`T`** = `TypeVar('T')`

**`REPLAY_QUEUE_WAIT_SECONDS`** = `2.0`


## class `AudioSendQueue(asyncio.Queue[T], Generic[T])`

### `__init__(self, maxsize: int) -> None`

### `put_nowait(self, item: T) -> None`

### `oldest_queued_age(self, now: float) -> float`

Seconds the oldest still-queued item has waited; -1 when nothing is queued.

### `async get(self) -> T`

### `note_written(self, item: T) -> None`

### `discard(self, item: T) -> None`

An item was dequeued but will not be written (dead/closed leg).

### `async wait_for_capacity(self, limit: int | None = None, timeout: float | None = None) -> None`

**Internal methods**

### `_get(self) -> T`
