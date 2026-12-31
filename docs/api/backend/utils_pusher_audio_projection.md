# `utils.pusher_audio_projection`

<small>`utils/pusher_audio_projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_audio_projection.py)</small>

Keep the live playback projection fresh without rediscovering its prefix per write.

**`PROJECTIONS`** = `Counter('omi_pusher_audio_file_projection_total', 'Pusher playback projection refreshes', ['mode'])`

**`FULL_CAUSES`** = `('disabled', 'forced', 'no_paths', 'no_inventory', 'listing_expired', 'point_read_failed', 'order_fallback', 'projection`

**`FULL_DISCOVERIES`** = `Counter('omi_pusher_audio_file_full_discovery_total', 'Pusher playback full discoveries by cause', ['cause'])`

**`CLOSE_RETRY_BUDGET`** = `2`

**`REFRESH_SECONDS`** = `300`

**`MAX_CONVERSATIONS`** = `128`

**`MAX_CHUNKS`** = `2048`

**`MAX_MARKER_RETRIES`** = `record_projection_rebuild.MAX_MARKERS_PER_BATCH`

**`MARKER_CLOSE_SECONDS`** = `3.0`

**`MARKER_ATTEMPT_SECONDS`** = `1.25`

**`MARKER_WRITES`** = `Counter('omi_pusher_projection_debt_total', 'Best-effort projection marker handoffs', ['outcome'])`


## class `Inventory`

Decorators: `dataclass`

- **`chunks`** = `list[dict[str, Any]]`
- **`files`** = `list[dict[str, Any]]`
- **`listed_at`** = `float`

## class `PusherAudioProjection`

Socket-owned metadata only. Loss, eviction and ambiguity mean full rebuild.

Cache encoded inventory only. Recompute raw coverage overlays from the
existing pack index every flush; those fragments are not append-only.

### `__init__(self, uid: str, *, on_refresh = None)`

### `refresh(self, conversation_id: str, paths: list[str] | None = None, *, force: bool = False) -> bool | None`

### `finish(self, conversation_id: str) -> bool | None`

### `async finish_pending(self, conv_id: str, deleted_conversations: set[str], identity_refreshed: set[str]) -> bool`

### `async defer_close_refresh(self, conv_id: str, paths = None, *, closing: bool = True) -> bool`

Write debt before optional discovery; capacity overflow stays cold debt.

### `async defer_rebuild(self, conv_id: str) -> bool`

Success means a committed write, never only a scheduled task.

### `async persist_pending(self) -> None`

Total socket-cleanup budget, independent of the number of debts.

**Internal methods**

### `_remember_durable_debt(self, cid: str, versions) -> None`

### `_defer_rebuild_legacy(self, conv_id: str) -> bool`

Original optional-debt handoff, unchanged with fast closure disabled.

### `_start_marker_task(self) -> None`

### `async _persist_markers(self) -> None`

## Functions

### `enabled() -> bool`

### `get_uploaded_audio_chunks(uid: str, conversation_id: str, paths: List[str]) -> List[Dict[str, Any]]`

`@object_get_reader(Reader.PLAYBACK_INVENTORY)`

Read exact encoded objects; never discover siblings or raw archive packs.

Regional objects win at duplicate paths, matching list_audio_chunks.
A missing/unknown object refuses the incremental projection.
