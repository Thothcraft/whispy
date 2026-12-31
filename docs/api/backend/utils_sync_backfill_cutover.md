# `utils.sync.backfill_cutover`

<small>`utils/sync/backfill_cutover.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/backfill_cutover.py)</small>

Bounded mixed-revision guard for direct and sequenced backfill tasks.

**`QUIET_SECONDS`** = `30 * 60`

**`LEGACY_QUIET_KEY`** = `'sync_backfill:uid_sequencer:quiet_until'`

**`DIRECT_KEY_PREFIX`** = `'sync_backfill:uid_sequencer:direct:'`

**`WAIT_LOG_PREFIX`** = `'sync_backfill:uid_sequencer:wait_log:'`

**`WAKE_KEY_PREFIX`** = `'sync_backfill:uid_sequencer:wake:'`


## Functions

### `uid_hash(uid: str) -> str`

### `note_direct_admission(uid: str, job_id: str) -> None`

A direct job may start later; reserve its UID for a bounded run time.

### `refresh_direct_run(uid: str, job_id: str) -> None`

A queued direct task can start long after admission; renew from start.

### `quiet_remaining(uid: str) -> tuple[int, str]`

Return a conservative wait and the direct job ID, if registered.

### `direct_remaining_for_uid(uid: str) -> tuple[int, str]`

### `should_log_wait(uid: str) -> bool`

### `claim_wake(uid: str, deadline: int) -> bool`

### `release_wake(uid: str, deadline: int) -> None`

## Internal functions

### `_key(key: str) -> str`
