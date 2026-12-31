# `utils.sync.content_id`

<small>`utils/sync/content_id.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/content_id.py)</small>

Stable, privacy-safe identities for sync batches across job re-uploads.

## Functions

### `compute_sync_content_id(uid: str, paths: Iterable[str]) -> str`

### `compute_sync_segment_id(uid: str, path: str) -> str`

Stable identity for one VAD segment across job-directory changes.
