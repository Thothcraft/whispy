# `utils.retrieval.turn_refs`

<small>`utils/retrieval/turn_refs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/turn_refs.py)</small>

Ephemeral owned-record refs, populated by read tools rather than evidence text.

This is addressability, not write authorization or ownership. Domain services
still verify the authenticated owner on every mutation. Never parse record
content, titles, model arguments or historical messages into this registry.

## class `TurnRefs`

Decorators: `dataclass`

- **`seen`** = `set[tuple[str, str]]`

## Functions

### `initialize_turn_refs(configurable: Any) -> TurnRefs`

### `register_record_ref(configurable: Any, collection: str, record_id: Any) -> None`

Read producers call this only for owned records admitted to model output.

### `tool_error(code: str, message: str, **details: Any) -> str`

### `resolve_edit_ref(configurable: Any, collection: str, record_id: Optional[str], *, parameter: str, default_to_attachment: bool = False) -> tuple[Optional[str], Optional[str]]`

Resolve a default target and enforce attached-chat addressability for any ID tool.
