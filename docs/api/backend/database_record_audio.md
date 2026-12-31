# `database.record_audio`

<small>`database/record_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_audio.py)</small>

Transactional record-audio closure and cross-session upload custody metadata.

## class `RecordUploadCapacityExceeded(ValueError)`

The persisted producer map cannot accept another token.

## Functions

### `seal_record_audio(uid: str, conversation_id: str, *, firestore_client = None) -> RecordSealRefusal | None`

Resolve the persisted owner at closure, across websocket sessions.

Upload failures are sticky across reconnects. Only the separate full-proof
repair path may clear one; a later clean session cannot certify lost audio.
Return None on success, otherwise a closed, content-free refusal reason.

### `observe_record_sealed(client, uid, conversation_id, ref, *, source_revision, admitted, refresh_revision = False)`

Shared fail-open, deletion-fenced observation after a real seal commits.

### `set_record_upload_pending(uid: str, conversation_id: str, session: str, pending: bool, *, producer = None, firestore_client = None, late_observation = None)`

Track a session's buffered/in-flight audio before accepting its first frame.

Lease expiry removes only producer liveness, never the retained-tail proof.
Clear only this producer's token after its successful drain.

### `abandon_record_upload_session(uid: str, conversation_id: str, session: str, *, firestore_client = None) -> bool`

Attest that one producer stopped, never that its tail was projected.

The caller must first stop its tasks and settle all in-flight executor work.
Preserve the token for repair's archive/tail proof; never recreate a row or
affect a reconnect's different token. Retries preserve the first attestation.

### `mark_record_upload_failed(uid: str, conversation_id: str, *, firestore_client = None) -> bool`

Persist a terminal upload/drop refusal before the session forgets it.

### `renew_record_token_lease(uid, conversation_id, *, source, session = None, producer = None, firestore_client = None, late_observation = None)`

Renew observed signals; upload custody uses a separate exact-token fence.

Manifest heartbeats never invalidate revisions or count accepted appends.
Serve-only frames after a complete seal re-arm partial continuation.
