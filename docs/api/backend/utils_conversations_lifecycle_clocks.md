# `utils.conversations.lifecycle_clocks`

<small>`utils/conversations/lifecycle_clocks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/lifecycle_clocks.py)</small>

Named conversation clocks; dual-written within the existing storage transaction.

Segment storage remains replace-by-array. An append-only store can produce the
same clock patch later without changing lifecycle readers.

## Functions

### `utc(value: Any) -> datetime | None`

### `speech_clock(uid: str, row: Mapping[str, Any]) -> datetime | None`

### `activity_updates(uid: str, current: Mapping[str, Any], arrival_at: datetime, *, segments: Sequence[Mapping[str, Any]] = (), started_at: Any = None) -> dict[str, Any]`

Monotonic activity and actual speech end, never empty-flush speech time.

### `segment_activity_updates(uid, current, at, live_segments, started_at)`

### `overlap_snapshot(uid, conversation, persisted)`

Carry recording evidence across the Conversation DTO seam.

### `overlap_fields(uid, row)`
