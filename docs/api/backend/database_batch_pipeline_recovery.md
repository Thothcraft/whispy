# `database.batch_pipeline_recovery`

<small>`database/batch_pipeline_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_recovery.py)</small>

Restrictive lease revocation for privacy-fenced work, without resurrection.

**`PROVIDER_STATES`** = `frozenset({'provider_pending', 'provider_running', 'vendor_held'})`

**`PRIVACY_DEFER_FIELDS`** = `frozenset({'available_at'})`


## Functions

### `quarantine_fenced(client: Any, namespace: str, segment_id: str, now: float) -> bool`

Remove only fenced detached leases/retries from recovery scans.

Rechecks the fence in this transaction. It cannot clear the privacy fence,
requeue content, change its immutable identity or publish any result.
D's erasure outbox retains ownership of audio and ordered-log cleanup.

### `privacy_defer_update(until: float) -> dict`

### `defer_privacy_blocked_record(client: Any, namespace: str, segment_id: str, until: float, now: float) -> bool`

Move a due, privacy-blocked record_pending row off the drain page until `until`.

The record drainer's claim is a full job write, so the store flush privacy
fence refuses it and the row stayed due forever, starving every row behind
the oldest page. This write is exempt from that fence because it is an
UPDATE of the existing job document (Firestore refuses an update of a
missing document, so a purged job is never recreated) that changes
available_at only. The fence is rechecked here: an allowed row is left to
the normal claim, and erasure keeps ownership of a blocked one.

## Internal functions

### `_check_privacy_defer_fields(update: dict) -> dict`
