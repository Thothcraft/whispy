# `utils.conversations.backfill_stats`

<small>`utils/conversations/backfill_stats.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/backfill_stats.py)</small>

Counts-only transcript triage; overlapping speech is counted once.

## Functions

### `transcript_stats(segments: Any) -> dict[str, int | float]`

### `classify(stats: dict[str, Any], has_audio: bool, *, seconds: float, words: int) -> str`

### `same_timestamp_revision(left: datetime, right: datetime) -> bool`

datetime equality alone drops Firestore's sub-microsecond revision precision.
