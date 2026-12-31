# `utils.sync.safety_wal_metrics`

<small>`utils/sync/safety_wal_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/safety_wal_metrics.py)</small>

Low-cardinality safety-WAL dual-write measurements.

**`WAL_SECONDS_SKIPPED`** = `_counter('sync_safety_wal_seconds_skipped', 'WAL seconds covered by live audio')`

**`AUDIO_BYTES_NOT_STORED`** = `_counter('sync_safety_wal_audio_bytes_not_stored', 'Decoded PCM bytes suppressed')`

**`SEGMENTS_DEDUPED`** = `_counter('sync_safety_wal_segments_deduped', 'Sync segments already represented by live text')`


## Functions

### `suppressed_pcm_bytes(audio_bytes: bytes, survivors: list) -> int`

Bytes omitted by the partial-survivor uploader, expressed as 16k PCM.

## Internal functions

### `_counter(name: str, description: str) -> Counter`
