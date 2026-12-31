# `utils.batch_pipeline.artifact_reupload`

<small>`utils/batch_pipeline/artifact_reupload.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/artifact_reupload.py)</small>

Exact-content missing-input repair, without a new projection or ledger owner.

## Functions

### `async restore_upload(store, uid, content_id, paths, *, source, should_lock, conversation_id, client_device_id, client_platform, intake_context, artifacts, decode = None)`

Only the metadata-proven missing spans enter compute again.

`content_id` is the router's HMAC of the complete original bytes/names. Every
decoded unit must match the original ordered capture/duration boundaries;
decoder drift or changed binding fails closed, retaining phone custody.
Projected siblings are not staged, and no unit is language-probed. Staged repair
inputs stay in the ordinary durable outbox after an uncertain CAS reply.

## Internal functions

### `_repair_plan(store, uid, content_id, source, should_lock, conversation_id, client_device_id, client_platform)`

### `_hold(reason)`

### `_repair_evidence(store, binding, snapshots, intake_context)`

The original projection inputs, from the durable intake record only; holds when absent.

Admission records the frozen lineage fields and each unit's language decision
(lead 6d0246). Repair restages with both as recorded: the retried request's
lineage fields are discarded, and no unit is probed again. A legacy intake
has neither, so it holds with phone custody and its audio intact.

### `_original_unit(jobs, index, unit)`

### `_commit_restore(protocol, uid, content_id, snapshots, uris, count, expected)`
