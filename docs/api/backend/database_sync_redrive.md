# `database.sync_redrive`

<small>`database/sync_redrive.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_redrive.py)</small>

Durable custody for accepted work whose Redis execution record expired.

**`COLLECTION`** = `'sync_redrive_required'`

**`STATS_COLLECTION`** = `'sync_redrive_stats'`

**`BACKLOG`** = `Gauge('sync_redrive_required', 'Accepted obligations retained for operator redrive')`

**`DEADLINE`** = `Gauge('sync_redrive_nearest_deadline_timestamp_seconds', 'Earliest source deadline; 0 if empty')`

**`UNKNOWN_DEADLINE`** = `Gauge('sync_redrive_unknown_deadline', 'Obligations without an exact source deadline')`


## Functions

### `prepare(transaction: Any, client: Any, uid: str, job_id: str, payload: dict, accepted_at: datetime) -> dict`

Read all custody/stat documents before caller starts any writes.

The stats document counts unresolved handoffs, not process-local events.
Source deadline is exact only when supplied by custody metadata. Otherwise
accepted_at is a conservative attention deadline: source creation predates
acceptance and the one-day lifecycle is not a guaranteed recovery window.

### `retain(transaction: Any, prepared: dict) -> None`

Write the handoff atomically with caller's scheduling changes.

### `preserve_missing_job(uid: str, job_id: str, payload: dict, *, firestore_client: Any = None) -> str`

Under the worker run-lock, retain its exact request before ACK; never delete bytes.

### `refresh_metrics(*, firestore_client: Any = None) -> None`

Read the durable aggregate on every Scheduler tick; no UID metric labels.

### `converge_legacy_completion(*, job_id: str, uid: str, content_id: str | None, run_lock_token: str | None, firestore_client: Any = None) -> dict | None`

Read durable success under a legacy lock before provider execution.

No ledger epoch is bound. The existing Redis CAS verifies the same legacy
token when publishing the result. Read errors and lost locks fail closed.
