# `services.users.account_deletion`

<small>`services/users/account_deletion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/users/account_deletion.py)</small>

**`ACCOUNT_DELETION_WIPE_COMPLETED`** = `'Account Deletion Wipe Completed'`

**`ACCOUNT_DELETION_WIPE_FAILED`** = `'Account Deletion Wipe Failed'`

**`_ACCOUNT_DELETION_TELEMETRY_DISTINCT_ID`** = `'omi-service:account-deletion'`

**`_DELETION_HEARTBEAT_INTERVAL_SECONDS`** = `60`


## class `PurgeFailure(TypedDict)`

- **`operation`** = `str`
- **`error`** = `str`

## class `PurgeResult(TypedDict)`

- **`required_failures`** = `list[PurgeFailure]`
- **`best_effort_failures`** = `list[PurgeFailure]`
- **`vectors_deleted`** = `int`
- **`recordings_deleted`** = `int`

## class `DeletionBillingError(RuntimeError)`

### `__init__(self, subscription_id: str | None, error: Exception)`

## class `_ProtectedWipeRequired(RuntimeError)` *(internal)*

An unprotected executor encountered an armed deletion.

## Functions

### `delete_account_credentials(uid: str) -> None`

Revoke UID-bearing credentials that live outside users/{uid}.

### `purge_derived_user_data(uid: str) -> PurgeResult`

Purge a user's derived data outside Firestore.

Required failures must block the Firestore wipe because those IDs are
stored in Firestore and may become unrecoverable after ``delete_user_data``.
Best-effort failures are safe to retry independently or leave behind.

### `async run_deletion_wipe_with_lease(uid: str, retry_count: int, terminal: bool, token: str, wipe_job_id: str | None = None) -> bool`

Own renewal until the cleanup thread finishes, even if HTTP is cancelled.

### `background_wipe_user_data(uid: str, retry_count: int = 0, terminal: bool = False, lease_lost: Event | None = None, *, erase_claim: tuple[str, str] | None = None) -> bool`

### `enqueue_deletion_wipe(uid: str, wipe_job_id: str)`

Dispatch the account-deletion wipe using the configured durable mechanism.

### `purge_user_conversation_index(uid: str) -> None`

Remove Typesense's owner documents; failures keep the wipe retryable.

### `start_account_deletion(uid: str, reason: str | None = None, reason_details: str | None = None, *, grace: bool = False, erase_now: bool = False) -> dict[str, Any]`

### `account_deletion_status(uid: str) -> dict[str, Any]`

Owner-facing deletion state and metadata-only loss summary.

### `restore_account_deletion(uid: str) -> dict[str, Any]`

Restore the existing uid while the grace marker is still restorable.

### `reconcile_pending_deletion_wipes(limit: int = 100) -> dict[str, int]`

Retry incomplete grace admission actions and re-enqueue due wipes.

Called by a periodic worker (cron, Cloud Scheduler, or startup hook) to drain
incomplete grace actions and the ``wipe_status in ('pending', 'failed', 'retrying')``
backlog left behind when a durable task enqueue or worker execution failed.

Also recovers stale legacy ``'deleting_auth'`` records. The worker owns
Firebase Auth deletion, so the durable intent itself is sufficient recovery
authority; new admissions atomically create ``pending`` instead.

Each wipe is atomically claimed via a Firestore transaction before
re-enqueueing, so concurrent workers or overlapping scheduler runs cannot
double-enqueue the same wipe.

Returns a summary dict with counts of re-enqueued and skipped wipes.

## Internal functions

### `_historical_memory_ids(uid: str) -> list[str]`

Enumerate historical provider identities through the universal owner.

### `_delete_memory_maintenance_registry(uid: str) -> None`

Remove the content-free global inventory marker during account wipe.

### `_required_failures_from_purge_result(purge_result: object) -> list[PurgeFailure]`

### `_purge_failures(purge_result: object) -> tuple[list[PurgeFailure], list[PurgeFailure]]`

### `_emit_deletion_telemetry(uid: str, event: str, properties: dict[str, object]) -> None`

### `async _renew_deletion_wipe_lease(uid: str, token: str, stop: asyncio.Event, lost: Event, short_erase_lease: bool) -> None`

### `_mark_wipe_failed_after_enqueue_error(uid: str, error: Exception)`

### `_retry_firestore_write(fn: Callable[[], Any], *, uid: str, fail_msg: str, on_failure: Literal['raise', 'log'], max_attempts: int = 3, retry_delay: float = 0.5) -> Any`

Retry a transient Firestore write, then raise or log on persistent failure.

### `_cancel_subscription_for_account_deletion(uid: str) -> None`

### `_run_immediate_deletion_steps(uid: str) -> None`

Run admission actions, leaving protected credential deletion to the wipe.

### `_account_deletion_result(status: str, wipe_at: datetime | None = None) -> dict[str, Any]`

### `_summary_count(value: Any) -> int`

### `_deletion_due_at(value: Any) -> datetime | None`
