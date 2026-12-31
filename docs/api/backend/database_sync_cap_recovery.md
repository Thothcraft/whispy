# `database.sync_cap_recovery`

<small>`database/sync_cap_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_cap_recovery.py)</small>

Piece-lineage proof committed in the exact conversation-ingest transaction.

**`RESULT_DOCUMENT_BUDGET`** = `768 * 1024`


## class `RecoveryIngestFenced(RuntimeError)`

An expired/replaced recovery attempt cannot append conversation content.

## Functions

### `bounded_provider_updates(row: dict, piece: str, updates: dict) -> dict`

### `ingest_hooks(uid: str, context: dict, incoming: dict)`

### `ingested_piece(uid: str, hold_id: str, piece: str) -> dict | None`

### `provider_checkpoint(uid: str, context: dict, updates: dict) -> bool`

Fence dispatch start/result before another attempt may reuse this piece.
