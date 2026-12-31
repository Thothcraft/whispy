# `utils.batch_pipeline.retry_policy`

<small>`utils/batch_pipeline/retry_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/retry_policy.py)</small>

Shared quarantine transition and bounded lease-expiry recovery.

## Functions

### `quarantine_job(tx, job: dict, now: float, reason: str) -> None`

### `expire_lease(tx, job, now, *, stage_policy, candidates, observations, defer)`

### `observe_recovery(outcome, metrics) -> None`
