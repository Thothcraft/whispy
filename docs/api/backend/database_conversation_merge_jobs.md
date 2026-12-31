# `database.conversation_merge_jobs`

<small>`database/conversation_merge_jobs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_merge_jobs.py)</small>

Atomic merge admission and renewable leases in the finalization outbox.

Lifecycle owns every caller. Source rows carry an exact job binding; an expired
worker cannot restore a source admitted by a newer job. Recovery before source
retraction cleans the provisional target before releasing the source claims.

**`COLLECTION`** = `'conversation_finalization_jobs'`

**`KIND`** = `'conversation_merge'`

**`LEASE`** = `timedelta(minutes=10)`


## Functions

### `client_for(client: Any) -> Any`

### `admit(uid: str, conversation_ids: list[str], reprocess: bool, *, firestore_client: Any = None) -> dict | None`

### `claim(job_id: str, *, generation: int | None = None, firestore_client: Any = None) -> dict | None`

### `owned(job: dict, epoch: int, now: datetime) -> bool`

### `renew(job_id: str, epoch: int, *, phase: str | None = None, firestore_client: Any = None) -> bool`

### `finish(job_id: str, epoch: int, *, firestore_client: Any = None) -> bool`

### `begin_recovery(job_id: str, *, firestore_client: Any = None) -> dict | None`

### `finish_recovery(job_id: str, epoch: int, *, firestore_client: Any = None) -> bool`

## Internal functions

### `_now() -> datetime`

### `_source(client: Any, uid: str, cid: str) -> Any`
