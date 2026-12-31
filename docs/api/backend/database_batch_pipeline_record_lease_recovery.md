# `database.batch_pipeline_record_lease_recovery`

<small>`database/batch_pipeline_record_lease_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_record_lease_recovery.py)</small>

Re-arm the existing partial continuation without rewriting completed work.

## Functions

### `recovery_segment(uid, cid)`

### `prepare_recovery(client, tx, uid, cid, row, revision, now)`

Read all authorities before writes; return a row patch and deferred job write.

A separate coordinator leaves completed/leased original units and their
immutable projection bindings alone. Partial continuation fills empty audio
spans, including interior gaps, and preserves existing annotated text.
