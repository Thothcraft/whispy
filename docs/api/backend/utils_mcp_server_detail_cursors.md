# `utils.mcp_server.detail_cursors`

<small>`utils/mcp_server/detail_cursors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/detail_cursors.py)</small>

Authenticated transcript positions; no uid, conversation id or content in tokens.

Owner and view are authenticated as associated data, never serialized into the
cursor. A domain-separated application key works across serving replicas and
restarts. Missing key material fails closed; cursors never authorize a read.

## Functions

### `encode_detail_cursor(*, uid: str, filters: Dict[str, Any], position: Dict[str, int]) -> str`

### `decode_detail_cursor(token: Any, *, uid: str, filters: Dict[str, Any]) -> Dict[str, int]`

## Internal functions

### `_derive_key(secret: str) -> bytes`

`@functools.lru_cache(maxsize=8)`

### `_cipher() -> AESGCM`

### `_context(uid: str, filters: Dict[str, Any]) -> bytes`
