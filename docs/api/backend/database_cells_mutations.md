# `database.cells.mutations`

<small>`database/cells/mutations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/mutations.py)</small>

Exactly-once application of optimistic space mutations through CellStore.

## class `SpaceMutationNotFoundError(LookupError)`

## class `SpaceMutationConflictError(RuntimeError)`

### `__init__(self, response: dict[str, Any])`

## Functions

### `apply_space_mutation(store: CellStore, space_id: str, *, actor_uid: str, entity: str, entity_id: str, client_mutation_id: str, base_revision: datetime | int, operation: dict[str, Any], now: float) -> tuple[dict[str, Any], bool]`

## Internal functions

### `_current_row(conn: Any, space_id: str, entity: str, entity_id: str) -> dict[str, Any] | None`
