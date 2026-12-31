# `utils.batch_pipeline.live_upload`

<small>`utils/batch_pipeline/live_upload.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/live_upload.py)</small>

Cold WAL admission fence for a registered live record, including rollback.

No frame/segment/pusher path calls this. A named WAL reuses the record result
only after its PCM is proven covered by that record's pinned raw references.
An unproven/late tail remains client-owned; it never starts a second GPU job.

**`_MEMOIZED_WAITS`** = `frozenset({RecordUploadWait.RECORD_JOBS_MISSING, RecordUploadWait.RESERVATION_PENDING})`


## class `RecordUploadRoute(Enum)`

- **`LEGACY`** = `'legacy_owned'`
- **`BATCH`** = `'batch_owned'`

## class `RecordUploadWait(StrEnum)`

- **`TARGET_UNRESOLVED`** = `'target_unresolved'`
- **`RESERVATION_PENDING`** = `'reservation_pending'`
- **`OWNER_CLAIM_RACED`** = `'owner_claim_raced'`
- **`OWNER_CONTEXT_MISMATCH`** = `'owner_context_mismatch'`
- **`RECEIPT_STATUS_MISSING`** = `'receipt_status_missing'`
- **`CONTENT_RECEIPT_CONFLICT`** = `'content_receipt_conflict'`
- **`RECORD_JOBS_MISSING`** = `'record_jobs_missing'`
- **`AUDIO_COVERAGE_UNPROVEN`** = `'audio_coverage_unproven'`
- **`ALIAS_CONFLICT`** = `'alias_conflict'`
- **`ARTIFACT_LOOKUP_FAILED`** = `'artifact_lookup_failed'`
- **`COVERAGE_CHECK_FAILED`** = `'coverage_check_failed'`
- **`ALIAS_WRITE_FAILED`** = `'alias_write_failed'`
- **`RECEIPT_STATUS_READ_FAILED`** = `'receipt_status_read_failed'`

## Functions

### `async conversation_pending(reason: RecordUploadWait, uid: str, conversation_id: str | None)`

### `async memoized_record_wait(uid, conversation_id) -> JSONResponse | None`

Repeat a recent conversation-level custody wait before any upload work.

### `async registered_record_response(*, uid, conversation_id, content_id, paths, source, client_device_id, byok_enabled = False, recording_session_id = None, loaded_conversation = None, policy = None, legacy_mode = None, evidence: IntakeRouteEvidence | None = None, before_coverage = None, capture_claims = None) -> JSONResponse | RecordUploadRoute | None`

## Internal functions

### `_pending(reason: RecordUploadWait, record: str | None = None, *, path: str = '-', memo: str = '-')`

### `_record_key(uid: str, conversation_id: str | None) -> str | None`

### `_pcm(wav)`

### `_upload_identity(paths)`

Count and total bytes on disk; the byte hash itself is ``content_id``.

``compute_sync_content_id`` already HMACs the basename and the SHA-256 of
every uploaded file, so a memo keyed on it can never move to different
bytes. Carrying the count and the sizes beside it makes that property
legible at the key, and keeps it true for any adapter that supplies its own
content id. Both are free: the files are already on temp disk.

### `_coverage_wait_key(uid, conversation_id, content_id, jobs, upload_identity)`

### `_covered(paths, jobs, artifacts)`

### `_unproven(cause: str) -> bool`

### `async _legacy_mode(legacy_mode, uid)`

The caller's mode, else one off-loop read (a cold process gets its bounded first wait).

### `async _legacy_final_pass_route(uid, conversation_id, store, legacy_mode) -> RecordUploadRoute`

``legacy_final_pass_v1`` keeps today's route in ``on``; after that, re-home or hold.

In ``draining``/``dark`` legacy can no longer serve this conversation, so a
successful re-home routes the upload to batch intake. A held re-home (a live
legacy job for the uid, a lost CAS) keeps the LEGACY route: the router's fence
answers the shipped in-progress ACK and the client retries.

### `async _legacy_takes_new_owner(policy, legacy_mode, uid, language = None) -> bool`

An ownerless conversation goes to legacy only at ``on``: for a narrowed uid,
or (batch eligibility, lead 41e13b) a conversation language known to be
unsupported by batch Parakeet.

Outside ``on`` legacy may take no new owner (M3 re-review): batch owns it even
for a narrowed uid, as intake widens such an upload anyway. The mode is read
only when the policy would otherwise pick legacy.

### `async _language_exclusion(store, uid, conversation)`

Only a new owner/re-home needs this preference read; rollback adds no IO.

### `async _answer_registered_upload(store, uid, conversation_id, content_id, paths, source, client_device_id, row, content, prior, jobs, before_coverage) -> JSONResponse`
