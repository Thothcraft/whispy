# `utils.sync.job_retry_policy`

<small>`utils/sync/job_retry_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/job_retry_policy.py)</small>

Retry fingerprints retained when terminal sync jobs release their claim.

## Functions

### `terminal_repeat_failure_kwargs(job: dict[str, Any]) -> dict[str, str | None]`

Carry a terminal job's strike through racing poll/task claim cleanup.
