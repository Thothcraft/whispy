# `database.quiet_check_retirement`

<small>`database/quiet_check_retirement.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/quiet_check_retirement.py)</small>

Quiet-check identity and retirement, independent of finalization admission.

## Functions

### `quiet_check_id(uid: str, conversation_id: str) -> str`

### `restore_quiet_check_in_transaction(transaction: Any, client: Any, uid: str, conversation_id: str, conversation: dict[str, Any]) -> None`

Restore existing custody atomically with a processing-to-live rollback.

The caller has read the owner and supplies its proposed live state.
Only a previously owed quiet job is restored; indexed replay picks it up
immediately and a new generation fences deliveries from before admission.

### `stop_quiet_check(job_id: str, generation: int, *, failure_code: str | None = None, firestore_client: Any = None) -> None`

A delivered worker may retire only its own generation.

### `stop_quiet_check_for_conversation(uid: str, conversation_id: str, *, firestore_client: Any = None) -> bool`

Retire immediately after a lifecycle commit, fenced against a live reopen.

Read the latest job and conversation together: an old post-commit cleanup
must not cancel a successor armed after a concurrent reopen. Missing jobs
are never created. A missing/merged/hidden/non-live owner owes no quiet wake.

### `stop_quiet_checks_for_job(job_id: str, *, firestore_client: Any = None) -> None`

Converge quiet debt when a terminal worker knows only its outbox ID.

### `stop_quiet_checks_for_account(uid: str, *, firestore_client: Any = None, page_size: int = 450) -> None`

Retire global quiet jobs after recursive account erasure, in bounded pages.

The existing UID single-field index suffices. Filter kind locally so normal
finalization jobs keep their own retention/ownership policy. Latest-owner
transactions still protect a concurrently reopened conversation.

## Internal functions

### `_retire(transaction: Any, ref: Any, *, failure_code: str | None = None) -> None`

### `_record_deferred_retirement(operation: str) -> None`
