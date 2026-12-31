# `utils.conversations.action_item_extraction`

<small>`utils/conversations/action_item_extraction.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/action_item_extraction.py)</small>

Apply extraction guards before either replacement, refresh or candidate capture.

## Functions

### `filter_extracted_items(uid: str, items: Sequence[Any], *, conversation: Any = None) -> list[Any]`

### `action_items_for_write(uid: str, conversation: Any, now: datetime, canonical_fields: Callable[[Any, Any], dict[str, Any]]) -> list[dict[str, Any]]`

Project only admitted extraction items to the shared initial/refresh write payload.

## Internal functions

### `_field(item: Any, name: str) -> Any`
