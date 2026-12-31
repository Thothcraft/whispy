# `utils.batch_pipeline.upload_coalescing`

<small>`utils/batch_pipeline/upload_coalescing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/upload_coalescing.py)</small>

Durable raw-upload custody before unit admission, with per-upload receipts.

The narrow first cohort is ordinary batch uploads to one explicit target,
with a recording identity, known supported language, no alternate decoder,
no coverage claims or early capture clocks, no provider/BYOK/native record.
Everything else takes existing per-upload admission. No encoded audio is
concatenated: the sealed raw files use the existing canonical decoder.

**`EVENTS`** = `Counter('omi_batch_upload_coalescing_total', 'Pre-unit custody outcomes; no identities', ['outcome'])`

**`SCAN_EVENTS`** = `Counter('omi_batch_upload_coalescing_scan_total', 'Strict scan outcomes; no identities', ['outcome'])`

**`SCAN_SECONDS`** = `Histogram('omi_batch_upload_coalescing_scan_seconds', 'Leader scan pass duration including group IO')`

**`SCAN_SUCCESS`** = `Gauge('omi_batch_upload_coalescing_scan_last_success_seconds', 'Last completed healthy leader scan')`


## Functions

### `queued(member)`

### `member_status(store, uid, intake, read_status)`

### `async offer(store, artifacts, seed, *, arguments, context, language, policy, now = None)`

Called only after ordinary route/privacy selection, before unit staging.

### `async drain_group(store, artifacts, group_id, *, admit_upload = None, now = None, scan = None)`

### `async drain(store, *, leader)`

## Internal functions

### `_pack(paths, arguments)`

### `_unpack(body, directory)`

### `async _drain_scan(store, scan)`
