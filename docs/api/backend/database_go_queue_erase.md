# `database.go_queue_erase`

<small>`database/go_queue_erase.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/go_queue_erase.py)</small>

Durable, generation-bound receipts for the account wipe's Go queue barrier.

**`ERASE_DEADLINE`** = `timedelta(minutes=15)`

**`ARMED_AT`** = `'go_queue_erase_armed_at'`

**`RECEIPT_AT`** = `'go_queue_erase_receipt_at'`

**`WIPE_AT`** = `'go_queue_erase_wipe_started_at'`

**`CLAIM`** = `'go_queue_erase_claim'`

**`CLAIM_EXPIRES_AT`** = `'go_queue_erase_claim_expires_at'`

**`ERASE_LEASE_SECONDS`** = `180`

**`ERASE_GRANT_DURATION`** = `timedelta(seconds=25)`

**`PROTECTED_ATTEMPT`** = `'go_queue_erase_protected_attempt'`

**`PATH`** = `'go_queue_erase_path'`

**`RECOVERY_QUEUE_ID`** = `'go_queue_erase_recovery_queue_id'`

**`ORDER_UNKNOWN`** = `'go_queue_erase_prior_wipe_unknown'`


## Functions

### `running_stale_window(marker: dict, default: timedelta) -> timedelta`

### `claim_fingerprint(token: str) -> str`

### `mark_wipe_running(transaction, ref, job_id: str, claim: str, operation_id: str) -> bool`

`@transactional`

### `valid_recovery_queue_id(value: object) -> bool`

### `record(uid: str, job_id: str, claim: str, step: Step, path: str | None = None, *, expires: datetime | None = None, queue_id: str | None = None)`

### `summarize(now: datetime, markers) -> dict[str, int]`

Count matured cohorts by arming time, including those with no receipt.

### `readback(now: datetime, collection) -> dict[str, int]`

Read aggregate evidence from the authoritative marker collection.

## Internal functions

### `_generation_due(marker: dict[str, Any]) -> object`

### `_record(transaction, client, ref, uid: str, job_id: str, claim: str, step: Step, path: str | None, expires: datetime | None, queue_id: str | None)`

`@transactional`
