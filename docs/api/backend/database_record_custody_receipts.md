# `database.record_custody_receipts`

<small>`database/record_custody_receipts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_custody_receipts.py)</small>

Short-lived finish receipts; the active repair CronJob owns their expiry.

**`RETENTION_SECONDS`** = `24 * 60 * 60`

**`PAGE_SIZE`** = `128`

**`MAX_PER_RUN`** = `10000`


## Functions

### `expires_at(now)`

### `expired_page(client, *, now, budget)`

`@read_origin('job:record_custody_receipts:expired_page')`

### `prune(client, *, now, budget)`

Bound each pass and every RPC; a saturated page resumes next CronJob.
