# `utils.batch_pipeline.record_projection_rebuild`

<small>`utils/batch_pipeline/record_projection_rebuild.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_projection_rebuild.py)</small>

Socket-independent playback discovery and bounded original validation; no custody authority.

## Functions

### `projection_owner_gone(uid: str, conversation_id: str) -> bool`

Deletion intent and hard absence; the cold commit rechecks privacy atomically.

### `projected_chunks(uid, cid, chunks, *, validate_raw = False, diagnostics = None, reuse_manifest_bodies = False)`

### `discover(uid, cid, *, strict_raw = False, fallback = None, validate_raw = False, diagnostics = None, reuse_manifest_bodies = False)`

Snapshot before LIST; share the full rebuild with pusher's live cache.

### `rebuild(uid: str, cid: str) -> bool | Literal['no_objects'] | None`

Full metadata rebuild with deletion/privacy and prior projection CAS.

None retains debt for incomplete discovery. Uncovered originals are decoded
under fixed budgets; no audio object is created, rewritten or deleted.
