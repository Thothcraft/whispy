# `utils.sync.vad_segments`

<small>`utils/sync/vad_segments.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/vad_segments.py)</small>

Shared legacy sync VAD grouping and duration cap; no model imports.

**`MAX_VAD_SEGMENT_SECONDS`** = `int(os.getenv('SYNC_MAX_VAD_SEGMENT_SECONDS', '300'))`


## Functions

### `merge_and_cap_vad_segments(voice_segments: list, max_seconds: int = MAX_VAD_SEGMENT_SECONDS) -> list`
