# `database.cells.receipts`

<small>`database/cells/receipts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/receipts.py)</small>

Bounded mutation-receipt maintenance, independent of device-feed retention.

**`MUTATION_RECEIPT_RETENTION_SECONDS`** = `90 * 24 * 3600.0`

**`MUTATION_RECEIPT_PURGE_LIMIT_MAX`** = `500`


## class `Receipts`

- **`pool`** = `Pool`

### `purge_mutation_receipts(self, space_id: str, *, now: float, limit: int = 500) -> int`

Delete at most one bounded batch; replay protection ends after receipt expiry.
