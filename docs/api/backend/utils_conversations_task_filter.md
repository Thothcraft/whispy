# `utils.conversations.task_filter`

<small>`utils/conversations/task_filter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/task_filter.py)</small>

Resumable server-wide task filtering over the existing browse/search owners.

## class `TaskFilterUnavailable(Exception)`

## class `TaskFilterCursorError(ValueError)`

## class `_BrowsePosition(TypedDict)` *(internal)*

- **`after`** = `str`

## class `_SearchPosition(TypedDict)` *(internal)*

- **`page`** = `int`
- **`offset`** = `int`

## Functions

### `async task_conversation_page(uid: str, filters: TaskConversationPageRequest, *, budget: ListReadBudget, browse_page: Callable[[Optional[str], str], Awaitable[tuple[list[tuple[str, Optional[_Row]]], bool]]], search_page: Callable[[int], Awaitable[dict[str, Any]]], presence: Callable[[list[str]], Awaitable[dict[str, bool]]], can_recover_locked: Callable[[_Row], bool] | None = None) -> dict[str, Any]`

Filter before pagination, retaining the exact raw position at every stop.

Sparse matches can require several requests. A bounded intermediate page
carries a continuation even when empty; no prefix is labelled the full set.

## Internal functions

### `_eligible_rows(candidates: list[tuple[Optional[_Position], Optional[_Row]]], filters: TaskConversationPageRequest, allow_locked: bool) -> list[_Row]`

### `_sign(payload: bytes) -> bytes`

### `_encode(position: _Position, scope: str) -> str`

### `_decode(token: str, scope: str) -> _Position`
