# `utils.screen_frames.store`

<small>`utils/screen_frames/store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_frames/store.py)</small>

Composite (Firestore + GCS + cache) operations for screen frames.

The Firestore-only CRUD lives in database/screen_frames.py, mirroring the
photos subcollection exactly (contract §8). This module is the layer above
it that also touches GCS — the same split as delete_conversation_audio_files
(GCS, utils/other/storage.py) being called alongside
database.conversations.delete_conversation (Firestore-only) from the router,
rather than folding the GCS call into the DB layer.

**`MAX_CLEANUPS_PER_DRAIN`** = `5`


## Functions

### `persist_screen_frame_docs(uid: str, conversation_id: str, frame_docs: List[Dict[str, Any]]) -> bool`

Upsert already role/rank-assigned frame Firestore docs.

Returns False if the parent conversation no longer exists (mirrors
store_conversation_photos' check-parent-exists behavior) — callers must
treat that as "nothing was persisted," including not counting the
corresponding writer-side GCS objects as reachable content anymore.

### `delete_screen_frame(uid: str, conversation_id: str, frame_id: str) -> bool`

Delete one frame's Firestore doc, both GCS objects, and cached signed
URLs. Returns whether the Firestore doc existed. GCS/cache deletion runs
unconditionally either way — contract §8: a delete that leaves bytes in
the bucket is a bug, not a partial success.

A frame another environment wrote (its doc records a different bucket) is
not this environment's to delete: it is reported as absent and untouched.

### `delete_conversation_screen_frames(uid: str, conversation_id: str) -> int`

Delete every screen frame for a conversation: Firestore docs + both GCS
objects each + cached signed URLs each.

This is the function wired into the conversation-delete path (contract
§8). It must run before the parent conversation doc is deleted —
Firestore does not cascade subcollection deletes.

The conversation is going away, so every frame doc goes with it. Bytes in
another environment's bucket are deleted best-effort from that bucket:
this environment may lack access, and that must not block the delete.

### `drain_screen_frame_cleanups(limit: int = MAX_CLEANUPS_PER_DRAIN) -> int`

Delete bytes another environment recorded as undeletable, for THIS environment's bucket.

Bounded and best effort: called opportunistically from this environment's
screen-frame routes (no scheduled job owns BUCKET_SCREEN_FRAMES). A record
is removed only after its objects are gone.
