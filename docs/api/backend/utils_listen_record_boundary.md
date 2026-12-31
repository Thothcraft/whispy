# `utils.listen_record_boundary`

<small>`utils/listen_record_boundary.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/listen_record_boundary.py)</small>

Event-loop-owned frame reservations for an ordered recording close.

Reservations start synchronously at dequeue, before archive/STT can yield. A
retired current binding maps subsequent frames to the existing unlinked custody
route until a successor exists. No byte buffer or background task lives here.

## class `AudioFrameLease`

Decorators: `dataclass`

- **`boundary`** = `'ListenRecordBoundary'`
- **`conversation_id`** = `str | None`

### `__enter__(self)`

### `__exit__(self, error_type, error, traceback)`

## class `ListenRecordBoundary`

### `__init__(self, capacity: int)`

### `frame(self, conversation_id: str | None) -> AudioFrameLease`

### `retire(self, conversation_id: str, *, current: str | None = None) -> None`

### `ready(self, conversation_id: str) -> bool`
