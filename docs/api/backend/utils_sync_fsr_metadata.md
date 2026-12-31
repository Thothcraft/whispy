# `utils.sync.fsr_metadata`

<small>`utils/sync/fsr_metadata.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/fsr_metadata.py)</small>

Live metadata reads for sync decisions that never consume photos or text.

These reads are deliberately not cached: redirect/deletion/cleanup revisions
must be checked again after external bridge effects, including audio copying.

**`READS`** = `Counter('omi_sync_backfill_metadata_reads_total', 'Sync metadata-only reads, without conversation photo hydration', ['op`

**`BRIDGE_FIELDS`** = `[ENGINE_FIELD, EPOCH_FIELD, 'sync_bridge_pending', 'id', 'deleted', 'sync_merged_into', 'sync_merged_from', 'smart_merge`

**`PROVENANCE_FIELDS`** = `['id', 'client_device_id', 'started_at', 'finished_at', 'record_lane_owner', 'source', 'uses_custom_stt', 'deleted']`


## Functions

### `read_metadata(database: Any, uid: str, conversation_id: str, *, operation: str) -> dict | None`
