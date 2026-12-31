# `database.dream_dirty`

<small>`database/dream_dirty.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/dream_dirty.py)</small>

Cheap post-write signals; flag off performs no I/O. Payloads contain ids only.

**`DIRTY`** = `_dirty_counter()`


## Functions

### `after_write(collection: str)`

### `notify(uid: str, refs: list[tuple[str, str]]) -> None`

## Internal functions

### `_dirty_counter() -> Counter`
