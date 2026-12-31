# `database.account_deletion_grace`

<small>`database/account_deletion_grace.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/account_deletion_grace.py)</small>

Persistence and transactional transitions for restorable deletions.

## class `DeletionGraceIntent(TypedDict)`

Result of admitting or joining a grace-window deletion intent.

- **`wipe_job_id`** = `str`
- **`dispatch_claimed`** = `bool`
- **`mode`** = `Literal['created', 'joined', 'legacy']`
- **`wipe_status`** = `str`
- **`wipe_due_at`** = `datetime | None`

## Functions

### `aware_utc_datetime(value: Any) -> datetime | None`

### `mark_user_deletion_grace_intent(uid: str, wipe_due_at: datetime) -> DeletionGraceIntent`

`@cache_writer('deletion_marker_cache')`

Create or join a restorable deletion marker without dispatching a wipe.

### `promote_grace_to_immediate(uid: str) -> dict | None`

`@cache_writer('deletion_marker_cache')`

Make an existing grace intent immediately wipeable for an erase-now request.

### `mark_user_deletion_grace_actions_complete(uid: str, wipe_job_id: str) -> bool`

`@cache_writer('deletion_marker_cache')`

### `restore_user_deletion(uid: str) -> str`

`@cache_writer('deletion_marker_cache')`

Cancel a grace-period wipe unless the due-time worker has won the race.

### `grace_wipe_is_due(data: dict, now: datetime) -> bool`

### `pending_grace_wipes(docs, limit: int, now: datetime) -> list[dict]`

Select incomplete admission receipts and deadline-expired grace wipes.

### `claim_due_grace_txn(transaction, doc_ref, uid: str, data: dict, now: datetime, *, operation_id: str, preimage = None) -> str | None`

## Internal functions

### `_mark_user_deletion_grace_intent_txn(transaction, doc_ref, wipe_job_id: str, wipe_due_at: datetime)`

`@transactional`

### `_promote_grace_to_immediate_txn(transaction, doc_ref, generated_job_id: str) -> dict | None`

`@transactional`

### `_mark_user_deletion_grace_actions_complete_txn(transaction, doc_ref, wipe_job_id: str) -> bool`

`@transactional`

### `_restore_user_deletion_txn(transaction, doc_ref, *, operation_id: str) -> str`

`@transactional`
