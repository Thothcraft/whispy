# `utils.sync.worker_job`

<small>`utils/sync/worker_job.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/worker_job.py)</small>

One isolated backfill execution process. The parent owns sequencer heartbeats.

No HTTP request budget or budget-replacement enqueue exists on this path.

**`_KEY_CREDENTIAL_ENV`** = `('SERVICE_ACCOUNT_JSON', 'GOOGLE_APPLICATION_CREDENTIALS', 'FIREBASE_AUTH_CREDENTIALS_PATH')`


## Functions

### `drop_blank_credential_env() -> None`

### `bootstrap() -> None`

### `identity(lease: dict) -> dict`

### `async renew_run(job_id: str, token: str, stop: asyncio.Event, owner: asyncio.Task) -> None`

### `async cleanup_terminal(payload: dict, job: dict) -> None`

### `async execute(lease: dict, client: ControlClient) -> bool`

`@with_batch_privacy_attempt`

### `async run(lease: dict) -> int`

### `async process_entry(lease: dict) -> None`

### `main() -> None`
