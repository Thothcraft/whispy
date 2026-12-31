# `database.cells.errors`

<small>`database/cells/errors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/errors.py)</small>

Typed cell failures shared by writes and the device feed.

## class `CellWriteError(RuntimeError)`

### `__init__(self, space_id: str, message: str)`

## class `CellContentionExhausted(FirestoreContentionExhausted)`

### `__init__(self, space_id: str)`

## class `CellSpaceUnavailable(CellWriteError)`

Retryable admission failure: missing enrollment or a durable wipe fence.

- **`code`** = `'cell_space_unavailable'`
- **`retryable`** = `True`

### `__init__(self, space_id: str)`

## class `BaseRevisionMismatch(CellWriteError)`

### `__init__(self, space_id: str, current_rev: int | None)`

## class `MutationIdReused(CellWriteError)`

### `__init__(self, space_id: str, client_mutation_id: str)`
