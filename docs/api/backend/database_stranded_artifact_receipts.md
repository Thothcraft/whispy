# `database.stranded_artifact_receipts`

<small>`database/stranded_artifact_receipts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/stranded_artifact_receipts.py)</small>

Signature and single-attempt transaction for the SCA-2283 historical repair.

**`START`** = `datetime(2026, 10, 15, tzinfo=timezone.utc)`

**`CUTOFF`** = `datetime(2026, 11, 19, 4, 30, tzinfo=timezone.utc)`

**`RPC`** = `{'timeout': 5, 'retry': None}`


## Functions

### `signature(snapshot, now)`

### `proof(client, receipt, identity, *, transaction = None)`

### `erase(client, receipt, tombstone_version, storage_client)`

Return false on stale proof. Storage/commit errors propagate to stop the run.
