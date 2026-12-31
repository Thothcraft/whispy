# `database.account_deletion_policy`

<small>`database/account_deletion_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/account_deletion_policy.py)</small>

Pure policy for the durable account-deletion authority.

This module intentionally depends on no higher application layer so database,
service, and transport boundaries make the same fail-closed decision.

**`ACCOUNT_DELETION_ACCESS_ALLOWED_STATUSES`** = `frozenset({'cancelled', 'billing_failed'})`

**`ACCOUNT_DELETION_INVALID_STATUS`** = `'__invalid_account_deletion_status__'`

**`ACCOUNT_DELETION_GRACE_STATUS`** = `'pending_deletion'`

**`ACCOUNT_DELETION_RESTORABLE_STATUSES`** = `frozenset({'pending_deletion', 'pending'})`

**`DELETION_WIPE_RETRY_BASE_DELAY`** = `timedelta(minutes=5)`

**`DELETION_WIPE_RETRY_MAX_DELAY`** = `timedelta(hours=1)`


## Functions

### `deletion_wipe_retry_delay(attempts: int) -> timedelta`

Back off failed wipe retries without making accepted deletion terminal.

### `deletion_billing_error_is_already_gone(error: object) -> bool`

Recognize historical billing failures that no longer block erasure.

This is only a reconciliation filter. The worker still checks Stripe's
current state before deleting Auth; arbitrary outages are not eligible.

### `normalize_account_deletion_status(*, marker_exists: bool, raw_status: object) -> str | None`

Normalize marker state without treating malformed markers as misses.

### `account_deletion_blocks_access(status: str | None) -> bool`

Deny every existing marker unless its state explicitly restores access.

### `account_deletion_marker_blocks_access(*, marker_exists: bool, raw_status: object) -> bool`

Apply the shared access decision to an already-read marker snapshot.

### `account_deletion_restorable(status: str | None) -> bool`

Whether the owner can still cancel the deletion and keep their data.
