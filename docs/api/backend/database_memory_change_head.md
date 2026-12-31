# `database.memory_change_head`

<small>`database/memory_change_head.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_change_head.py)</small>

Atomic, content-free invalidation for released memory query projections.

Installed on the GAPIC commit boundary, so document, batch, transaction,
sync and async writes (including hard deletes and field transforms) share the
same atomic change head. The source operation's response remains unchanged.
Non-atomic bulk writes permanently disqualify an owner before any source write.

**`SOURCE_COLLECTIONS`** = `frozenset({'memory_items', 'memories', 'memory_historical_overrides'})`


## Functions

### `owners(writes: Any) -> set[tuple[str, str]]`

### `head_write(root: str, uid: str, *, blocked: bool = False) -> Write`

### `augment_commit(request: Any) -> tuple[Any, int]`

### `install_write_heads() -> None`

## Internal functions

### `_wrap_commit(original: Any) -> Any`

### `_wrap_bulk(original: Any) -> Any`
