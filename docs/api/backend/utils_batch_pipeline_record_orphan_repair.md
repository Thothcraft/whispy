# `utils.batch_pipeline.record_orphan_repair`

<small>`utils/batch_pipeline/record_orphan_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_orphan_repair.py)</small>

Bounded, digest-approved recovery of stale batch-live in-progress captures.

Private plans stay in memory. Reports contain aggregate counts and audio seconds.
No storage deletion is performed; uncertain custody exits by operator re-run.

**`OPERATION`** = `'batch-live-inprogress-orphan-repair-v1'`

**`CAPTURE_PRIVACY_FIELDS`** = `('uses_custom_stt', 'private_cloud_sync_enabled', 'data_protection_level')`

**`EXITS`** = `{'register': 'normal_batch_pipeline', 'registered': 'normal_batch_pipeline', 'already_registered': 'normal_batch_pipelin`


## class `RegistrationReads`

Read-only canonical registration adapter, including live privacy reads.

### `__init__(self, tx, uid, cid)`

### `get(self, *args)`

### `check_privacy(self, *args, **kwargs)`

## class `RepairRefused(ValueError)`

## Functions

### `row_state(row)`

### `capture_privacy_refused(row)`

### `candidate_refusal(row, now)`

### `owner_privacy_read(tx, uid, expected_generation = None)`

### `privacy_read(tx, uid, conversation_ids = (), expected_generation = None)`

### `capture_privacy_read(tx, uid, cid)`

### `read_candidate(tx, uid, cid, now)`

### `retained_proof(store, uid, cid, generation, storage_client, artifacts)`

### `window_patch(proof)`

### `disposition(row, proof)`

### `plan_repair(store, paths, storage_client, artifacts, *, server_flags, now = None)`

### `apply_repair(store, plan, approved_digest, storage_client, artifacts)`

### `summary(plan)`
