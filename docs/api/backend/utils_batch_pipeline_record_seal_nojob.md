# `utils.batch_pipeline.record_seal_nojob`

<small>`utils/batch_pipeline/record_seal_nojob.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_nojob.py)</small>

One-time, digest-approved seal and registration of completed no-job captures.

Plans contain private identities in memory only. Public reports are aggregates.
Discovery scans at most 128 batch-live rows per page, including refused rows.

**`OPERATION`** = `'record-seal-nojob-v1'`

**`REGISTRATION_FIELDS`** = `('source', 'language', 'client_device_id', 'client_platform', 'uses_custom_stt', 'external_data')`


## class `RegistrationPlan`

Run the canonical registration logic without buffering any write.

### `__init__(self, transaction)`

### `get(self, *args)`

### `check_privacy(self, *args, **kwargs)`

### `put(self, table, key, value)`

## Functions

### `validate_server_flags(flags)`

### `row_state(row)`

### `conversation_path(value)`

### `discover(client, *, limit = 128, after = None)`

### `refusal(row, producer_proof, *, uid = None, repair_upload_failed = False)`

### `observe_existing_orphan(observation, producer_proof, *, repair_upload_failed = False)`

Inspect only the existing snapshot, after the transaction has finished.

### `registration(tx, uid, cid, row, server_flags)`

### `plan_backfill(store, paths, storage_client, artifacts, *, server_flags, producer_proof = None, repair_upload_failed = False)`

### `apply_backfill(store, plan, approved_digest)`

### `summary(plan)`
