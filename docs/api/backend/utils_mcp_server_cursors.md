# `utils.mcp_server.cursors`

<small>`utils/mcp_server/cursors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/cursors.py)</small>

Opaque pagination cursors for hosted MCP list tools.

A cursor is a base64url-encoded JSON document::

    {"v": 1, "k": <tool kind>, "u": <uid>, "p": <position>, "f": <filters fingerprint>}

``k`` binds the cursor to the tool that minted it, ``u`` blocks cross-user
reuse, and ``f`` is a fingerprint of the validated filter arguments so a
cursor minted for one filtered view cannot silently resume a different one.
The payload is not signed: a forged cursor only lets its owner page through
their own data, the same thing the ``offset`` argument already allows.

Position shapes:

- ``{"offset": n}`` — for backends that only accept an offset. ``n`` is the
  next item position in the same space the ``offset`` argument already uses.
- ``{"ts": str, "id": str}`` — a (timestamp, document id) keyset: the screen
  activity query stores ``timestamp`` strings and orders by
  ``(timestamp, __name__)``; the conversation list serializes ``created_at``
  as RFC 3339 and orders by ``(created_at, __name__)``.
- ``{"uml": str}`` — an opaque ``MemoryService.read_page`` continuation
  cursor for the memory list's keyset path.

**`CURSOR_VERSION`** = `1`

**`CURSOR_MAX_OFFSET`** = `100000`

**`CURSOR_MAX_TOKEN_CHARS`** = `4096`

**`_INVALID`** = `'Invalid cursor'`


## Functions

### `encode_cursor(*, kind: str, uid: str, position: Dict[str, Any], filters: Dict[str, Any]) -> str`

### `decode_cursor(token: Any, *, kind: str, uid: str, filters: Dict[str, Any]) -> Dict[str, Any]`

Validate a client-supplied cursor and return its position payload.

Raises ``ToolExecutionError(-32602)`` for malformed tokens and for cursors
minted for a different tool, user, or filter set.

### `offset_position(position: Dict[str, Any], *, maximum: int = CURSOR_MAX_OFFSET) -> int`

Extract a validated ``{"offset": n}`` position.

### `keyset_position(position: Dict[str, Any]) -> Tuple[str, str]`

Extract a validated ``{"ts", "id"}`` keyset position.

### `uml_position(position: Dict[str, Any]) -> str`

Extract a validated ``{"uml": str}`` memory-page position.

### `serialize_timestamp(value: Any) -> str`

Serialize a Firestore timestamp for a cursor position.

``DatetimeWithNanoseconds.rfc3339()`` keeps nanosecond precision so a
round-tripped boundary value cannot drift inside ``start_after``.

### `timestamp_keyset_position(position: Dict[str, Any]) -> Tuple[datetime, str]`

Extract a ``{"ts", "id"}`` position as a (datetime, doc id) keyset.

### `offset_page(fetched: List[Any], limit: int) -> Tuple[List[Any], int, bool]`

Slice a ``limit + 1`` lookahead fetch into (page, consumed, has_more).

``consumed`` is the number of fetched items the page covers, i.e. the
amount by which the next offset advances. ``has_more`` is true only when
the lookahead row exists, so a backend whose offset counts the same units
it returns never emits a dangling cursor.

### `resolve_offset_cursor(arguments: Dict[str, Any], *, kind: str, uid: str, filters: Dict[str, Any], offset: int) -> int`

Resolve the effective offset from a ``cursor`` argument, if present.

``cursor`` and a non-zero ``offset`` are mutually exclusive: accepting
both would make the resume position ambiguous.

## Internal functions

### `_invalid_cursor() -> ToolExecutionError`

### `_fingerprint(filters: Dict[str, Any]) -> str`
