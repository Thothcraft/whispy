# `utils.memory.index_window_cursor`

<small>`utils/memory/index_window_cursor.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/index_window_cursor.py)</small>

Versioned, query-bound memory index-window bookmarks; no bookmark-document read.

## class `BookmarkDict(dict)`

Cursor dict whose ``__deepcopy__`` keeps Firestore timestamp precision.

``BaseQuery._cursor_helper`` deep-copies the bookmark before compiling it,
and ``copy.deepcopy`` truncates a ``DatetimeWithNanoseconds`` to
microseconds, so an offset-by-one-visibility boundary could otherwise
re-serve the boundary row on every page. Copy everything else normally.

### `__deepcopy__(self, memo)`

## Functions

### `query_scope(parameters: dict) -> str`

### `encode_cursor(timestamp: datetime, document_id: str, scope: str) -> str`

### `decode_cursor(token: str, scope: str) -> tuple[datetime, str]`

Reject bad, expired, cross-user/filter or tampered cursors as ValueError.

## Internal functions

### `_ttl() -> int`

### `_signature(payload: bytes) -> bytes`
