# `database.cells.adapters`

<small>`database/cells/adapters/__init__.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/adapters/__init__.py)</small>

Registration seam for domain adapters supplied by the A lanes.

Registries are explicit objects owned by composition, never import-time global
state. Factories receive a CellTransaction and return the domain-typed view.

**`T`** = `TypeVar('T')`


## class `AdapterRegistry(Generic[T])`

### `__init__(self) -> None`

### `register(self, domain: str, factory: Callable[[CellTransaction], T]) -> None`

### `bind(self, domain: str, transaction: CellTransaction) -> T`

## Internal functions

### `__getattr__(name: str) -> Any`
