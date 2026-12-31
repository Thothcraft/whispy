# `utils.memory.v3.cursor`

<small>`utils/memory/v3/cursor.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/v3/cursor.py)</small>

Canonical module for ``utils.memory.v3.cursor`` (WS-G8b).

This module owns signed V3 pagination cursors.

**`_CURSOR_PREFIX`** = `'v3'`

**`_CURSOR_SCHEMA_VERSION`** = `1`

**`_KEYSET_ORDER`** = `('created_at_desc', 'memory_id_desc')`

**`_DEFAULT_MAX_LIMIT`** = `500`

**`_LEGACY_FIRST_PAGE_OVERRIDE_LIMIT`** = `5000`


## class `V3CursorError(ValueError)`

### `__init__(self, reason: str)`

## class `V3Keyset`

Decorators: `dataclass(frozen=True)`

- **`created_at_ms`** = `int`
- **`memory_id`** = `str`

## class `V3CursorContext`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`account_generation`** = `int`
- **`projection_generation`** = `int`
- **`filter_hash`** = `str`
- **`source`** = `str`
- **`read_mode`** = `str`
- **`now_epoch_seconds`** = `int`

## class `V3CursorClaims`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`account_generation`** = `int`
- **`projection_generation`** = `int`
- **`filter_hash`** = `str`
- **`source`** = `str`
- **`read_mode`** = `str`
- **`keyset`** = `V3Keyset`
- **`expires_at_epoch_seconds`** = `int`
- **`keyset_order`** = `tuple[str, str]`

## class `V3CursorPageRequest`

Decorators: `dataclass(frozen=True)`

- **`limit`** = `int`
- **`cursor`** = `str | None`
- **`allows_offset`** = `bool`
- **`applies_first_page_5000_override`** = `bool`

## Functions

### `create_v3_cursor(keyset: V3Keyset, context: V3CursorContext, secret: bytes, *, ttl_seconds: int) -> str`

Create an opaque, HMAC-signed memory `/v3` keyset cursor.

Pure/local only: no route, Firestore, Pinecone, provider, network, or
mutation work occurs here. Runtime `/v3` wiring remains a later blocked
slice.

### `parse_v3_cursor(cursor: str, context: V3CursorContext, secret: bytes) -> V3CursorClaims`

### `validate_v3_cursor_request(*, limit: int, cursor: str | None, offset: int | None) -> V3CursorPageRequest`

Validate memory cursor-mode request semantics without legacy offset behavior.

## Internal functions

### `_b64encode(raw: bytes) -> str`

### `_b64decode(value: str) -> bytes`

### `_canonical_json(payload: dict[str, Any]) -> bytes`

### `_signature(payload_segment: str, secret: bytes) -> str`
