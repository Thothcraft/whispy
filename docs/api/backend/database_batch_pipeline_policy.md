# `database.batch_pipeline_policy`

<small>`database/batch_pipeline_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_policy.py)</small>

Persist a unit's first fallback through a canonical sibling fence.

**`UNPINNED_REFUSAL`** = `'unpinned_policy_requires_server_flags'`


## class `UnpinnedPolicyRefused(ProjectionBlocked)`

An operator run met a unit with no stored stage part and no server flags.

### `__init__(self, stage: str)`

## Functions

### `recorded_policy(job: dict) -> dict | None`

### `policy_in_transaction(tx, job: dict, *, observations = None, candidates = None) -> BatchUnitPolicy`

### `admission_fallback(job)`

Called only by an admitting role, never a scheduler/projection role.

### `candidate_once(candidates, key, resolve)`

### `check_unit_privacy(tx, job)`

### `unit_anchor(tx, job)`

### `stage_in_transaction(tx, job, stage: Literal['projection'], *, observations = None, candidates = None, server_flags = PROCESS_ENVIRONMENT) -> ProjectionPolicy`

`@overload`

### `stage_in_transaction(tx, job, stage: Literal['scheduler'], *, observations = None, candidates = None, server_flags = PROCESS_ENVIRONMENT) -> SchedulerPolicy`

`@overload`

### `stage_in_transaction(tx, job, stage: Literal['recovery'], *, observations = None, candidates = None, server_flags = PROCESS_ENVIRONMENT) -> RecoveryPolicy`

`@overload`

### `stage_in_transaction(tx, job, stage: Literal['first_summary'], *, observations = None, candidates = None, server_flags = PROCESS_ENVIRONMENT) -> FirstSummaryPolicy`

`@overload`

### `stage_in_transaction(tx, job, stage: str, *, observations = None, candidates = None, server_flags = PROCESS_ENVIRONMENT) -> PolicyPart`

`@overload`

### `stage_in_transaction(tx, job, stage, *, observations = None, candidates = None, server_flags = PROCESS_ENVIRONMENT)`

CAS one owner part, serializing sibling segments through the same anchor.

An absent part is expected on new work. No other role's values are filled
here. Once present, even a partial dict uses code defaults without env.

`server_flags` selects where an absent part resolves from: the serving
process's own env (default), an explicit server settings mapping, or, for
None, nowhere (UnpinnedPolicyRefused before any write).

### `load_stage_policy(store, segment_id, stage, *, server_flags = PROCESS_ENVIRONMENT)`

### `refresh_disabled_recovery(store, segment_id, owner_id)`

Re-resolve a recovery-disabled snapshot while no paid intent exists.

A unit admitted during a recovery-off window otherwise holds that verdict
forever: its upload reads `processing` and only a prod write could release
it. Only a `held` unit with no `recovery` intent (so no provider call was
ever authorized) and a disabled recorded part is rewritten, and only to an
enabled policy. An enabled snapshot is never re-resolved or downgraded.
Returns the refreshed (job, policy), or None when nothing changed.

### `record_policy_observations(observations: Iterable[tuple[str, Any]]) -> None`

### `load_job_policy(store, segment_id: str)`
