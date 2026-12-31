# `utils.stt.diarization_turns`

<small>`utils/stt/diarization_turns.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/diarization_turns.py)</small>

Deterministic sweep for overlap activity and exclusive fallback turns.

## Functions

### `activity_regions(turns)`

### `overlap_regions(turns)`

### `exclusive_from_activity(turns)`

Longest active turn wins, stable label tie-break; no acoustic confidence claim.

Used only when an adapter/cache lacks native exclusive diarization. Preserve
overlaps separately so callers can distinguish this derived projection.
