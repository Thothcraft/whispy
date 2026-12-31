# `database.record_projection_rebuild`

<small>`database/record_projection_rebuild.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_projection_rebuild.py)</small>

Content-free playback repair debt; no seal, producer-token or object authority.

**`COLLECTION`** = `'record_projection_rebuild_jobs'`

**`KIND`** = `'record_projection_rebuild_due'`

**`MAX_MARKERS_PER_BATCH`** = `256`


## Functions

### `marker_id(uid, cid)`

### `mark_due(uid, cid, *, firestore_client = None)`

### `pending(uid, cid, *, firestore_client = None)`

### `pending_version(uid, cid, *, firestore_client = None)`

One bounded point read for demand repair and version-conditional retirement.

### `preflight_projection(uid, cid, *, firestore_client = None)`

Consent/privacy authority before demand discovery; commit still rechecks.

### `mark_many(uid, conversation_ids, *, firestore_client = None)`

One bounded cleanup RPC, rather than one timeout per socket obligation.

### `retire_observed(uid, cid, *, observed_update_time, firestore_client = None)`

Delete acknowledged metadata debt only if no writer replaced its version.

### `retire_empty(uid, cid, *, observed_update_time, firestore_client = None)`

Retire only observed empty debt with a transactionally clear producer map.

An absent or malformed map is unknown, not proof of quiescence. Reading
both documents makes a producer mint or marker replacement before commit
conflict with deletion. This never clears or interprets producer tokens.

### `apply_projection(uid, cid, payload, *, expected_audio_files, firestore_client = None)`

Cold repair only: deletion intent and projection CAS share the commit.
