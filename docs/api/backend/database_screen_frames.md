# `database.screen_frames`

<small>`database/screen_frames.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/screen_frames.py)</small>

Firestore CRUD for the `screen_frames` conversation subcollection.

This is a conversation subcollection exactly like `photos` in
database/conversations.py: same transactional-write-checks-parent-exists
shape, same batch-delete-before-parent-delete requirement (Firestore does
not cascade subcollection deletes), same @prepare_for_read / @prepare_for_write
/ @set_data_protection_level decorator stack. The difference is that a
screen frame's bytes live in GCS, not inline base64 here — the composite
functions that also touch GCS live in utils/screen_frames/store.py, not in
this module, matching how delete_conversation_audio_files (GCS) is called
alongside conversations_db.delete_conversation (Firestore-only) rather
than folded into it.

It lives in its own module, split out of database/conversations.py, purely
because that file is already over the repo's product-file line-count
ratchet (.github/scripts/check_product_file_line_count_ratchet.py,
THRESHOLD 1500) and may not grow further without a declared exception. This
block was one cohesive, self-contained addition — the natural thing to
extract rather than excuse.

**`_ENCRYPTED_TEXT_FIELDS`** = `('caption', 'screen_summary')`

**`LEGACY_SCREEN_FRAMES_BUCKET`** = `'based-hardware-dev-screen-frames'`

**`_ENV_STATE_FIELD`** = `'screen_frames_env_state'`

**`_LEGACY_STATE_FIELDS`** = `{'revision': 'screen_frames_revision', 'adjudicated_at': 'screen_frames_adjudicated_at', 'selection_fingerprint': 'scree`

**`SCREEN_FRAMES_FOREIGN_BUCKET_DROPPED_TOTAL`** = `Counter('screen_frames_foreign_bucket_dropped_total', "Screen-frame docs skipped because their bytes live in a bucket ot`

**`_CLEANUP_COLLECTION`** = `'screen_frame_cleanup'`

**`_CONTENT_WINDOW_FIELDS`** = `['started_at', 'finished_at', 'transcript_segments', 'transcript_segments_compressed', 'data_protection_level', 'audio_t`


## Functions

### `get_conversation_screen_frames(uid: str, conversation_id: str) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=_prepare_screen_frame_for_read)`

### `store_conversation_screen_frames(uid: str, conversation_id: str, frames: List[Dict[str, Any]], *, firestore_client: Any = None) -> bool`

`@set_data_protection_level(data_arg_name='frames')` `@prepare_for_write(data_arg_name='frames', prepare_func=_prepare_screen_frame_for_write, preserve_result=True)`

Upsert (merge) one or more screen_frame records.

Used both for a brand-new write from the writer boundary and for an
enforcement pass rewriting the role/rank of already-persisted survivors —
merge=True means either use is a no-op on fields not present in the
passed dict. Transactional and checks the parent conversation still
exists, exactly like store_conversation_photos.

### `delete_conversation_screen_frame_doc(uid: str, conversation_id: str, frame_id: str) -> bool`

Delete a single screen_frame Firestore document. GCS-agnostic — see
utils.screen_frames.store.delete_screen_frame for the composite delete
that also removes the GCS objects and cached signed URLs.

### `delete_conversation_screen_frame_docs(uid: str, conversation_id: str) -> int`

Delete every screen_frame Firestore document for a conversation.

IMPORTANT: Firestore does NOT cascade delete subcollections when you
delete a parent document — this must run before the parent conversation
doc is deleted, same contract as delete_conversation_photos.
GCS-agnostic — see utils.screen_frames.store.delete_conversation_screen_frames.

### `frame_storage_bucket(frame: Dict[str, Any]) -> str`

The bucket holding a frame doc's bytes; legacy docs belong to dev.

### `own_frames(frames: Iterable[Dict[str, Any]], bucket: Optional[str]) -> List[Dict[str, Any]]`

Frames whose recorded bucket is ``bucket``; none when no bucket is configured.

Every skipped frame is counted and logged (bucket names only, no frame
content), so a reader that silently loses frames to another bucket shows up.

### `record_screen_frame_cleanup(bucket: str, uid: str, conversation_id: str, frame_id: str, object_paths: List[str]) -> None`

### `list_screen_frame_cleanups(bucket: str, limit: int) -> List[Dict[str, Any]]`

### `delete_screen_frame_cleanup(doc_id: str) -> None`

### `get_conversation_screen_frame_doc(uid: str, conversation_id: str, frame_id: str) -> Dict[str, Any] | None`

One frame doc's raw fields (no decryption) — enough to check its bucket.

### `bump_conversation_screen_frames_revision(uid: str, conversation_id: str, *, bucket: str) -> int`

Atomically increment and return this bucket's ConversationScreenFrameSet
revision counter. Called once per enforcement pass (contract §7) — never per read.

### `get_conversation_screen_frames_revision(uid: str, conversation_id: str, *, bucket: str) -> int`

### `mark_conversation_screen_frames_adjudicated(uid: str, conversation_id: str, *, selection_fingerprint: str, bucket: str) -> datetime`

Record that an adjudication pass ran for this conversation, whatever it decided.

Distinct from the revision counter on purpose. `screen_frames_revision` only moves when a
frame was actually approved and persisted, so it cannot tell "never attempted" apart from
"attempted, and every candidate was rejected" — both read 0.

That difference matters more than a counter usually would. The candidates rejected on such a
pass are exactly the sensitive ones: the credentials, the DM window, the inbox. Without this
marker the client re-selects and re-uploads those same frames every time the note is reopened,
which turns the privacy gate into a repeating egress of the material it exists to refuse.

Scoped to `bucket`: a dev pass must not make a prod client skip adjudication.

### `get_conversation_screen_frames_adjudicated_at(uid: str, conversation_id: str, *, bucket: str, rpc_timeout: Optional[float] = None)`

### `get_conversation_screen_frames_marker(uid: str, conversation_id: str, *, bucket: str, rpc_timeout: Optional[float] = None) -> tuple[Any, Any]`

This bucket's (adjudicated_at, selection_fingerprint), in one bounded read.

### `get_conversation_content_window_fields(uid: str, conversation_id: str, *, rpc_timeout: Optional[float] = None) -> Dict[str, Any] | None`

Only what the content window needs (decoded segments), in one bounded read.

### `get_conversation_screen_frames_selection_fingerprint(uid: str, conversation_id: str, *, bucket: str)`

### `get_conversation_screenshot_sharing_enabled(conversation: Mapping[str, Any]) -> bool`

Default true for a conversation that predates this field (David's
ruling 2026-08-20).

### `set_conversation_screenshot_sharing_enabled(uid: str, conversation_id: str, enabled: bool) -> None`

## Internal functions

### `_prepare_screen_frame_for_write(data: Dict[str, Any], uid: str, level: str) -> Dict[str, Any]`

### `_decrypt_tolerant(value: Any, uid: str) -> Any`

### `_prepare_screen_frame_for_read(frame_data: Dict[str, Any], uid: str) -> Dict[str, Any]`

### `_has_stamped_bucket(frame: Dict[str, Any]) -> bool`

### `_state_key(bucket: str) -> str`

### `_state_payload(bucket: str, field: str, value: Any) -> Dict[str, Any]`

### `_rpc_bounds(rpc_timeout: Optional[float]) -> Dict[str, Any]`

### `_read_state(conversation_ref: Any, bucket: str, field: str, rpc_timeout: Optional[float] = None) -> Any`

### `_conversation_ref(uid: str, conversation_id: str) -> Any`
