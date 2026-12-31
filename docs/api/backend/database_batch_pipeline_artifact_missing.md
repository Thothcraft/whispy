# `database.batch_pipeline_artifact_missing`

<small>`database/batch_pipeline_artifact_missing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_artifact_missing.py)</small>

Operator-only, metadata-proven absence. Never completes a custody job.

**`REASON_CODE`** = `'batch_artifact_missing'`

**`PROOF_MAX_AGE_SECONDS`** = `30`


## class `ArtifactMissingStore`

### `__init__(self, store)`

### `reupload_snapshot(self, uid, content_id)`

Read-only repair plan for the exact, server-derived upload content ID.

### `restore_reupload(self, uid, content_id, snapshots, uris, now)`

Reclaim only missing inputs, retaining owner, dedupe and charge checkpoints.

A fresh legacy owner would use different per-segment IDs and cannot
dedupe batch projections. Reuse this exact upload and queue only the
absent units; projected siblings never re-enter compute or assignment.

### `apply(self, segment_id, snapshot, evidence, plan_digest, now)`

CAS the exact idle held unit and its content/privacy fences.

The caller obtains fresh evidence from ArtifactStore.missing_audio_evidence;
unknown/error metadata never reaches this transaction as proof. No ledger
ownership is released here: whole-content re-upload needs a separate
dedupe proof before it can take custody from this job.

**Internal methods**

### `_reupload_content(self, tx, uid, content_id)`

## Functions

### `artifact_missing(job: dict) -> bool`

### `fingerprint(job: dict) -> str`
