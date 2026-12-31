# `utils.batch_pipeline.no_speech`

<small>`utils/batch_pipeline/no_speech.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/no_speech.py)</small>

Strict-VAD classification and digest-approved no-speech terminal planning.

Planning is read-only: it decodes retained raw-live audio in memory, runs the
repository's strict local VAD, and never writes. Apply re-proves the exact row
revision and measurement before one fenced lifecycle close. No audio object or
conversation row is deleted; the operator undo restores the saved fields.

Every disposition is a closed label. Reports contain aggregate counts and
audio seconds only; identities, object paths and decoded audio never leave the
process.

**`SPEECH_LIMIT_SECONDS`** = `10.0`

**`MAX_RAW_OBJECTS`** = `4096`

**`MAX_AUDIO_SECONDS`** = `7200`

**`ACTIONABLE`** = `frozenset({'no_speech'})`


## class `NoSpeechRefused(ValueError)`

## Functions

### `discover(client, *, limit = 128, after = None, now = None)`

Newest-first bounded page of stale batch-live in-progress captures.

``after`` is the private cursor ``{'created_at': iso, 'path': path}``. A
page shorter than ``limit`` ends the pass and resets the cursor so the next
invocation revisits rows that appeared behind it.

### `plan_no_speech(store, paths, storage_client, *, run_id = None, now = None, pace = 0.0)`

### `apply_no_speech(store, plan, approved_digest, storage_client, *, ledger, pace = 0.0)`

### `summary(plan)`

## Internal functions

### `_snapshot(store, uid, cid)`

### `_job_exists(store, uid, cid)`

### `_raw_refs(storage_client, uid, cid)`

### `_measure(storage_client, uid, cid, refs, row)`

### `_legacy_chunks(storage_client, uid, cid)`

### `_classify(*, speech_seconds, raw_objects, legacy_objects)`

### `_measure_row(storage_client, uid, cid, row)`

Return (disposition, speech_seconds, audio_seconds, raw_objects, legacy_objects).

### `_reprove(store, storage_client, entry, now)`
