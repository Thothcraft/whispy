# `utils.retrieval.frame_request_storage`

<small>`utils/retrieval/frame_request_storage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/frame_request_storage.py)</small>

Owner-scoped pixel storage for frame-request evidence.

The queue database stores only this opaque storage id.  Objects are never
addressed by a caller-provided path and are removed at both conversation and
account deletion boundaries.

**`TEMPORARY_STORAGE_PREFIX`** = `'temporary-'`

**`PERMANENT_STORAGE_PREFIX`** = `'permanent-'`


## Functions

### `upload_frame_request_pixels(uid: str, storage_id: str, data: bytes, content_type: str) -> None`

### `delete_frame_request_pixels(uid: str, storage_id: str) -> None`

### `download_frame_request_pixels(uid: str, storage_id: str) -> bytes`

Read owner-authorized pixels from their declared storage tier.

### `copy_frame_request_pixels_to_permanent(uid: str, temporary_storage_id: str, permanent_storage_id: str) -> None`

Idempotently copy one temporary object into conversation-lifetime storage.

### `delete_frame_request_pixels_for_user(uid: str, storage_ids: list[str]) -> int`

### `delete_all_frame_request_pixels_for_user(uid: str) -> int`

Enumerate both frame-request tiers so orphaned IDs cannot survive a wipe.

## Internal functions

### `_bucket(*, permanent: bool) -> Any`

### `_is_permanent(storage_id: str) -> bool`

### `_object_name(uid: str, storage_id: str) -> str`
