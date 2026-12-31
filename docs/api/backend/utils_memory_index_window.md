# `utils.memory.index_window`

<small>`utils/memory/index_window.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/index_window.py)</small>

One page of historical index work per ordering, owned by a cursor request.

## class `MemoryIndexWindowLimit(Exception)`

A resumable raw window ended before the visible page filled.

### `__init__(self, lower_bound: tuple[int, str] | None = None)`

## Functions

### `position_cursor(uid: str, kind: str, position: tuple) -> str`

### `validate_window_cursors(state: Any, uid: str) -> None`

### `window_sort_key(memory: Any) -> tuple[int, str]`

### `peek_index_window(stream: Any)`

Return a head or a lower bound on every unscanned row in this source.

Once a raw window ends, another source's newer heads are safe to emit:
no unseen row can precede the last consumed raw position. In particular,
a created window consisting entirely of updated-stream duplicates must
not block an otherwise full updated page.

## Internal functions

### `_position_sort_key(stamp: Any, memory_id: str) -> tuple[int, str]`
