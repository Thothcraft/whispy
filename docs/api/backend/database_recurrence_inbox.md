# `database.recurrence_inbox`

<small>`database/recurrence_inbox.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/recurrence_inbox.py)</small>

Durable workflow-owned handoff for canonical recurrence signals.

**`RECURRENCE_INBOX_COLLECTION`** = `'task_recurrence_inbox'`

**`TASK_INTELLIGENCE_CONTROL_COLLECTION`** = `'task_intelligence_control'`

**`TASK_INTELLIGENCE_CONTROL_DOCUMENT`** = `'state'`


## class `RecurrenceGenerationMismatchError(RuntimeError)`

## Functions

### `enqueue_recurrence_signal(uid: str, signal: CanonicalRecurrenceSignal, *, account_generation: int, firestore_client: Any = None) -> RecurrenceInboxReceipt`

Persist before mutation; completed receipts never reopen within a generation.

### `list_pending_recurrence_receipts(uid: str, *, account_generation: int, limit: int = 100, firestore_client: Any = None) -> list[RecurrenceInboxReceipt]`

### `complete_recurrence_receipt(uid: str, receipt_id: str, *, outcome: RecurrenceOutcomeKind, account_generation: int, firestore_client: Any = None) -> None`

### `retry_recurrence_receipt(uid: str, receipt_id: str, *, error_code: str, account_generation: int, firestore_client: Any = None) -> None`

## Internal functions

### `_get_db(firestore_client: Any = None)`

### `_receipt_id(uid: str, loop_key: str, account_generation: int) -> str`

### `_receipt_ref(uid: str, receipt_id: str, *, firestore_client: Any = None)`

### `_control_ref(uid: str, *, firestore_client: Any = None)`

### `_validate_generation(snapshot: Any, *, uid: str, account_generation: int) -> None`

### `_from_snapshot(snapshot: Any) -> RecurrenceInboxReceipt`

### `_storage(receipt: RecurrenceInboxReceipt) -> dict[str, Any]`
