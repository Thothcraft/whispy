# `utils.sync.merge_dedupe`

<small>`utils/sync/merge_dedupe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/merge_dedupe.py)</small>

Shrink-only merge dedupe for offline sync transcript segments.

Exact absolute-range keys cover 207 retries. Live+offline / clock-offset merges
need text+slop matching so the same spoken lines are not appended twice (#4769).

Text+slop is batch-gated and length-gated so short repeated phrases ("yeah",
"okay") inside the slop window are not silently dropped.

**`_MERGE_TEXT_DUP_SLOP_SECONDS`** = `10 * 60`

**`_MERGE_TEXT_DUP_DURATION_RATIO`** = `0.25`

**`_MERGE_TEXT_DUP_MIN_CHARS`** = `20`

**`_MERGE_TEXT_DUP_MIN_WORDS`** = `4`


## Functions

### `fuzzy_live_match(left: str, right: str) -> bool`

Order-sensitive only; short instructions require exact tokens.

Eight-to-eleven-token lines cannot safely tolerate a changed instruction.
Longer lines require 0.95, deliberately stricter than the requested 0.9.

### `dedupe_segments_for_merge(conversation_started_at: float, existing_segments: list, incoming_segments: list, *, text_match_slop_seconds: float = _MERGE_TEXT_DUP_SLOP_SECONDS, duration_ratio_slop: float = _MERGE_TEXT_DUP_DURATION_RATIO, single_match_slop_seconds: float = 0, fuzzy_live_overlap: bool = False, estimated_offset_seconds: float | None = None) -> list`

Return incoming segments that are not already represented on the conversation.

Matching order (fail-closed / shrink-only):
1. Exact absolute wall-clock range (legacy retry after 207).
2. Exact conversation-relative range (same place on the timeline).
3. Batch-gated text+slop for clock-offset live+offline duplicates (#4769):
   only when enough eligible lines match (all remaining, or >=2), and only
   for text long enough that short repeated phrases are kept.
4. For a live explicit target, one eligible line in a mixed batch may be
   removed with the caller's much tighter single-match time bound.

## Internal functions

### `_normalize_merge_segment_text(text: str | None) -> str`

### `_text_eligible_for_slop_dedupe(text: str) -> bool`

### `_segment_abs_range(segment: dict) -> tuple[float, float]`

### `_is_text_clock_offset_duplicate(*, text: str, abs_start: float, duration: float, existing_text_index: list[dict], text_match_slop_seconds: float, duration_ratio_slop: float) -> bool`

### `_tokens(text: str) -> list[str]`

### `_same_known_speaker(left: dict, right: dict) -> bool`

### `_both_unidentified_speaker(left: dict, right: dict) -> bool`

### `_compatible_speaker(left: dict, right: dict) -> bool`

### `_same_live_voice(left: dict, right: dict) -> bool`

### `_duration_compatible(left: dict, right: dict) -> bool`

### `_live_windows(existing: list[dict]) -> list[dict]`

### `_fuzzy_survivors(existing: list[dict], incoming: list, slop: float, offset: float | None) -> list`
