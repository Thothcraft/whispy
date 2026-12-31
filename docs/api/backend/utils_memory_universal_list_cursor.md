# `utils.memory.universal_list_cursor`

<small>`utils/memory/universal_list_cursor.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/universal_list_cursor.py)</small>

Opaque composite cursor for universal mixed canonical+historical list reads.

Binds query authority (uid, include_archive, include_pending_processing, device
scope) into an HMAC-signed, versioned token so midstream clients cannot widen
access by tampering with the continuation token. Positions for each origin
advance independently so suppressed or filtered rows do not stall the merged
view.

Schema v3 stores exact microsecond keysets (never millisecond truncation) for:
- canonical emitted + raw scan positions
- historical updated_at-present raw scan
- historical created_at-only raw scan

Each historical document is partitioned into exactly one raw stream so dual
keyset continuation cannot omit rows under front inserts/deletes the way
offset paging did.

**`_CURSOR_PREFIX`** = `'uml'`

**`_CURSOR_SCHEMA_VERSION`** = `3`

**`_DEFAULT_TTL_SECONDS`** = `86400`

**`_SOURCE`** = `'universal_mixed_list'`

**`_READ_MODE`** = `'newest_first_mixed'`


## class `UniversalListCursorError(ValueError)`

### `__init__(self, reason: str)`

## class `StreamKeyset`

Exact Firestore order key: microsecond timestamp + document id (__name__).

Decorators: `dataclass(frozen=True)`

- **`updated_at_us`** = `int`
- **`memory_id`** = `str`
- **`index_window_cursor`** = `Optional[str]`

## class `UniversalListCursorState`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`include_archive`** = `bool`
- **`include_pending_processing`** = `bool`
- **`device_scope`** = `str`
- **`client_device_id`** = `Optional[str]`
- **`canonical`** = `Optional[StreamKeyset]`
- **`canonical_scan`** = `Optional[StreamKeyset]`
- **`historical`** = `Optional[StreamKeyset]`
- **`historical_updated_scan`** = `Optional[StreamKeyset]`
- **`historical_created_scan`** = `Optional[StreamKeyset]`
- **`canonical_exhausted`** = `bool`
- **`historical_updated_exhausted`** = `bool`
- **`historical_created_exhausted`** = `bool`
- **`view`** = `str`
- **`as_of`** = `Optional[str]`

## class `UniversalListCursorClaims`

Decorators: `dataclass(frozen=True)`

- **`state`** = `UniversalListCursorState`
- **`expires_at_epoch_seconds`** = `int`

## Functions

### `cursor_secret() -> bytes`

### `cursor_ttl_seconds() -> int`

### `encode_universal_list_cursor(state: UniversalListCursorState, *, secret: bytes, now_epoch_seconds: Optional[int] = None, ttl_seconds: Optional[int] = None) -> str`

### `decode_universal_list_cursor(cursor: str, *, uid: str, include_archive: bool, include_pending_processing: bool, device_scope: str, client_device_id: Optional[str], secret: bytes, view: str = 'released', as_of: Optional[str] = None, now_epoch_seconds: Optional[int] = None) -> UniversalListCursorClaims`

### `scope_fingerprint(device_scope: str, client_device_id: Optional[str]) -> str`

Stable content-free fingerprint for logging only.

## Internal functions

### `_b64encode(raw: bytes) -> str`

### `_b64decode(value: str) -> bytes`

### `_canonical_json(payload: dict[str, Any]) -> bytes`

### `_signature(payload_segment: str, secret: bytes) -> str`

### `_keyset_payload(keyset: Optional[StreamKeyset]) -> Optional[dict[str, Any]]`

### `_parse_keyset(payload: Any) -> Optional[StreamKeyset]`
