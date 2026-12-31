# `database.sync_recording_lineage`

<small>`database/sync_recording_lineage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_recording_lineage.py)</small>

Metadata-only reads of one live recording's rollover generations for sync binding.

Every live generation created while ``SYNC_LINEAGE_RESOLVE_ENABLED`` is on carries
``external_data.recording_origin_id`` (the client recording id the phone also
puts on its WALs). Both reads project routing metadata only: transcript text,
photos and speaker data are never fetched.

**`CONVERSATIONS_COLLECTION`** = `'conversations'`

**`LINEAGE_FIELD_PATHS`** = `('created_at', 'started_at', 'finished_at', 'source', 'client_device_id', 'is_locked', 'deleted', 'discarded', 'sync_mer`


## Functions

### `get_recording_generations(uid: str, origin_id: str, *, started_before: datetime, finished_after: datetime, limit: int, include_capture_evidence: bool = False, firestore_client: Any = None) -> list[dict[str, Any]]`

Newest-first generations that can overlap the upload's segment envelope.

Reads at most ``limit + 1`` documents so the caller can tell a complete
window from a truncated one.

### `get_recording_id_probe(uid: str, origin_id: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

### `get_origin_generation(uid: str, origin_id: str, *, limit: int, include_capture_evidence: bool = False, firestore_client: Any = None) -> list[dict[str, Any]]`

Rows bound to the origin recording id itself, for generations created before the origin stamp.

## Internal functions

### `_collection(uid: str, firestore_client: Any) -> Any`

### `_rows(query: Any) -> list[dict[str, Any]]`
