# `utils.conversations.speaker_grouping_storage`

<small>`utils/conversations/speaker_grouping_storage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/speaker_grouping_storage.py)</small>

Always-encrypted grouping sidecars inside the existing transcript write.

Provenance lasts with its transcript for safe reprocessing. Experimental identity
predictions expire after 30 days, independently of the account protection level.
No audio, vectors, extra storage calls or encryption-key network calls.
Compact batch timing provenance is deduplicated by unit and bounded per conversation.

**`FIELD`** = `'speaker_grouping_internal'`

**`MAX_SEGMENTS`** = `256`

**`MAX_BYTES`** = `64 * 1024`

**`MAX_ENCODED_BYTES`** = `96 * 1024`

**`MAX_TIMING_BYTES`** = `1024`

**`MAX_TIMING_UNITS`** = `1024`

**`MAX_TIMING_TOTAL_BYTES`** = `256 * 1024`

**`MAX_TIMING_TOTAL_ENCODED_BYTES`** = `384 * 1024`

**`PREDICTION_TTL_SECONDS`** = `30 * 24 * 60 * 60`


## Functions

### `protect_segments(segments: list[Any], uid: str) -> None`

Remove plaintext first; any optional encryption failure drops the evidence.

### `reveal_segments(segments: list[Any], uid: str) -> None`

## Internal functions

### `_unavailable(outcome: str) -> None`

### `_timing_record(record: dict[str, Any]) -> dict[str, Any] | None`

Validate the admission stamp and its provider partition before compaction.

### `_protect_timing_markers(pending, uid: str) -> None`

### `_timing_unit(record: dict[str, Any]) -> dict[str, Any] | None`
