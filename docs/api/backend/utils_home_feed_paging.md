# `utils.home_feed.paging`

<small>`utils/home_feed/paging.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/home_feed/paging.py)</small>

Value cursors and bounded two-way merge, independent of Firestore.

**`VERSION`** = `1`

**`KINDS`** = `('conversation', 'episode')`


## Functions

### `encode_cursor(uid: str, state: dict[str, Any], policy: str, secret: bytes) -> str`

### `decode_cursor(uid: str, cursor: str | None, policy: str, secret: bytes) -> dict[str, Any]`

### `key(row: dict[str, Any], kind: str) -> tuple[datetime, str, str]`

### `merge_page(state: dict[str, Any], fetch: Callable[[str, Any, int], list[dict[str, Any]]], project: Callable[[str, dict[str, Any]], dict[str, Any] | None], *, limit: int, scan_limit: int = 256, byte_limit: int = 262144, batch_size: int = 32) -> tuple[list[dict[str, Any]], bool, bool]`

Advance only CONSUMED source values, never a prefetched frontier.

Prefetched but unused candidates are queried again next page. This bounds
cursor size without skipping the losing stream or relying on anchor docs.
An exhausted budget keeps every unconsumed frontier, even on an empty page.
