# `utils.conversations.speaker_sync_store`

<small>`utils/conversations/speaker_sync_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/speaker_sync_store.py)</small>

Prove a speaker window on its timing store alone when the other store overlaps it.

Most pendant recordings hold two stored copies on independent clocks: ``.batch.enc``
from the live pusher and ``.opus.enc`` from sync upload. ``locate`` refuses a window
where any two spans overlap, yet a ``sync:`` segment was timed on the uploaded file,
so its own store can still prove it. A ``final:batch:`` unit can come from either
producer; only its admission-stamped ``provider_speaker.timing_store`` selects
the clock. Historical units without that stamp keep their refusal.

Only the per-window cohort reaches this. Everything else keeps today's refusal.

**`SPEAKER_SYNC_STORE_ENV`** = `'SPEAKER_SYNC_STORE_ENABLED'`

**`SPEAKER_BATCH_STORE_ENV`** = `'SPEAKER_BATCH_STORE_ENABLED'`

**`SYNC_STORE`** = `'sync'`

**`BATCH_STORE`** = `'batch'`


## Functions

### `in_sync_store(chunk: Mapping[str, Any]) -> bool`

### `in_batch_store(chunk: Mapping[str, Any]) -> bool`

### `in_store(chunk: Mapping[str, Any], store: str) -> bool`

### `sync_store_coverage(chunks: Sequence[Mapping[str, Any]], *, max_spans: int) -> PreparedAudioCoverage`

### `single_store_placements(uid: str, conversation_id: str, segments: Sequence[Any], placements: Mapping[str, AudioPlacement], index: PreparedAudioCoverage, started_at: float, deadline: float, *, max_spans: int) -> Dict[str, AudioPlacement]`

Windows refused for overlapping stores that their timing store alone proves.

## Internal functions

### `_store_coverage(chunks: Sequence[Mapping[str, Any]], store: str, *, max_spans: int) -> PreparedAudioCoverage`

Index one store's spans; one spanless or malformed object invalidates it.
