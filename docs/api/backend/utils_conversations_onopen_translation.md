# `utils.conversations.onopen_translation`

<small>`utils/conversations/onopen_translation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/onopen_translation.py)</small>

Bounded, opt-in detail translation after the owning route has authorized a read.

## Functions

### `translate_open_page(uid: str, conversation: dict[str, Any], cursor: str | None = None, *, service: TranslationService | None = None, clock: Callable[[], float] = time.monotonic) -> tuple[dict[str, Any], str, str | None]`

Return the same detail shape, a status, and an optional signed cursor.

## Internal functions

### `_revision(segments: list[dict[str, Any]]) -> str`

### `_materialization_revision(conversation: dict[str, Any], segments: list[dict[str, Any]]) -> str`

### `_cursor_secret(uid: str) -> bytes`

### `_encode_cursor(uid: str, payload: dict[str, Any]) -> str`

### `_decode_cursor(uid: str, cursor: str) -> dict[str, Any]`
