# `utils.batch_pipeline.record_seal_repair`

<small>`utils/batch_pipeline/record_seal_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_repair.py)</small>

Exact-job record seal repair. Plans stay private; public reports are aggregates.

**`LEDGER_OBSERVATION_SECONDS`** = `3`

**`ROW_FIELDS`** = `('record_lane_owner', 'record_upload_failed', 'record_upload_sessions', 'record_upload_revision', 'record_audio_closed',`


## Functions

### `seal_row_state(row)`

### `intake_wake_allowed(job, now)`

### `plan_digest(value)`

### `seal_refusal(job, row, *, producer_proof = None, producers_stopped = False, repair_upload_failed = False, repair_closed = False)`

### `observe_orphan_parked(job, row, refusal, *, seal_path)`

Aggregate-only telemetry; no identities, dispositions or writes change.

### `retained_tail_proof(job, row, storage_client, artifacts, *, check_budget = lambda: None, diagnostics = None)`

Shared retained-object and frozen/current-finish proof for operator seals.

### `validate_repair_tail(units, finish, *, diagnostic_end = None)`

Keep validation unchanged; carry only a closed bucket on tail refusal.

### `precheck_record_tail(uid, cid, chunks, storage_client, key, row, job, *, check_budget = lambda: None, decoded_tail = None)`

Refusal-only necessary condition; passing still requires the full walk.

A contained final object can end before the union. Under earlier-wins
trimming a singleton can refuse only a singleton listing; multi-object
short tails require the full walk. Keep rounding uncertainty in the walk.

### `plan_seals(store, job_ids, storage_client, artifacts, *, producer_proof = None, producers_stopped = False, check_budget = lambda: None, repair_upload_failed = False, repair_closed = False, wake_admission = False)`

### `apply_seals(store, plan, approved_digest, *, check_budget = lambda: None, outcomes = None, observation_counts = None)`

### `plan_summary(plan)`

## Internal functions

### `_job_state(job)`
