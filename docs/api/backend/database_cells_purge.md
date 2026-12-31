# `database.cells.purge`

<small>`database/cells/purge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/purge.py)</small>

Fail-closed deletion primitive, adapted from jobstore/dual_store.py purge_owner_now.

The space head lock serializes the fence, writes and purge across processes.

**`TABLES`** = `('cell_docs', 'change_log', 'sync_cursors', 'mutation_receipts')`


## class `Purge`

- **`pool`** = `Pool`

### `tombstone_space(self, space_id: str) -> None`

### `purge_space(self, space_id: str) -> int`

## Functions

### `lock_writable_space(conn, space_id: str) -> None`

## Internal functions

### `_tombstone(conn, space_id: str) -> None`
