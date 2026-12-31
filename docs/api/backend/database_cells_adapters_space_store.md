# `database.cells.adapters.space_store`

<small>`database/cells/adapters/space_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/adapters/space_store.py)</small>

Typed cell UoW composed over CellStore.run; no pools are created at import.

Each attempt owns its identity map. Rows are loaded under cell row locks, changed
rows are staged through put/delete, and CellStore remains the sole writer of seq,
feed and replay metadata. List methods push filters, ordering and limits to SQL.

**`T`** = `TypeVar('T')`

**`_MISSING`** = `object()`


## class `_Rows(MutableMapping)` *(internal)*

An attempt-local identity map, not an eager copy of the collection.

Mutation algorithms may edit a loaded row in place. Only changed addresses
are staged at the end of the body. Enumeration is explicit and SQL lists do
not enumerate this map. Missing keys retain CellTransaction's advisory lock.

### `__init__(self, owner, entity)`

### `__getitem__(self, key)`

### `__setitem__(self, key, value)`

### `__delitem__(self, key)`

### `__iter__(self)`

### `__len__(self)`

### `changed(self, key)`

### `stage(self)`

## class `_State` *(internal)*

### `__init__(self, owner)`

### `__getitem__(self, entity)`

### `__setitem__(self, entity, value)`

## class `CellSpaceTx`

- **`bound`** = `True`
- **`folders`** = `CellFolders`
- **`people`** = `CellPeople`
- **`action_items`** = `CellActionItems`
- **`goals`** = `CellGoals`
- **`workstreams`** = `CellWorkstreams`

### `__init__(self, raw, adapters)`

### `register_commit_fence(self, fence) -> None`

### `query(self, entity, where = '', params = (), order = 'entity_id COLLATE "C"', limit = None, offset = 0, *, columns = 'entity_id, doc')`

Internal SQL fragments are constants owned by domain adapters.

### `stage(self)`

**Internal methods**

### `_task_write(self)`

## class `CellSpaceStore`

- **`bound`** = `False`

### `__init__(self, pool, space_id: str, *, actor_uid = None)`

### `run(self, body: Callable[[SpaceTx], T]) -> T`

### `run_with_contention_retry(self, body: Callable[[SpaceTx], T], *, operation_name: str) -> T`
