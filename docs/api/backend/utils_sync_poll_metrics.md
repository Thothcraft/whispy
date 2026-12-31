# `utils.sync.poll_metrics`

<small>`utils/sync/poll_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/poll_metrics.py)</small>

Low-cardinality, process-local telemetry for the sync-poll cohort rollout.

**`ACTIVE_UID_WINDOW_SECONDS`** = `5 * 60`

**`MAX_ACTIVE_UIDS_PER_PROCESS`** = `50000`

**`TERMINAL_READ_DEDUPE_SECONDS`** = `24 * 60 * 60`

**`MAX_TERMINAL_JOBS_PER_PROCESS`** = `50000`

**`_HASH_SALT`** = `os.urandom(32)`

**`_LOCK`** = `threading.Lock()`

**`_ACTIVE_UID_COUNTS`** = `{'in': 0, 'out': 0}`


## Functions

### `record_sync_job_poll_request(uid: str | None) -> str`

Count one status request and return its low-cardinality cohort label.

### `record_active_sync_uploader(uid: str | None, status: dict[str, Any]) -> None`

Record a returned nonterminal job in the bounded active-uploader window.

### `record_first_terminal_read(uid: str | None, status: dict[str, Any]) -> None`

Observe completion visibility once per job per process, without storing IDs.

## Internal functions

### `_prune_active_uids(now: float) -> None`

### `_active_uploader_count(cohort: str) -> int`

### `_epoch_seconds(value: Any) -> float | None`
