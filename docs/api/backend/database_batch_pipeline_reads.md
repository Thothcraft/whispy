# `database.batch_pipeline_reads`

<small>`database/batch_pipeline_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_reads.py)</small>

Caller-budgeted, single-attempt read-only batch reference snapshots.

## class `ReadOnlySnapshot(firestore.Transaction)`

Public lifecycle access for the SDK's budgeted, manually begun snapshot.

### `bind_snapshot(self, transaction_id: bytes) -> None`

### `clear_snapshot(self) -> None`

## Functions

### `read_snapshot(store, body, budget)`
