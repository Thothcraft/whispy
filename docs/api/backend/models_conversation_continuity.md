# `models.conversation_continuity`

<small>`models/conversation_continuity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/conversation_continuity.py)</small>

Shared boundary arithmetic; callers supply their observed timeline coverage.

**`MEETING_END_GRACE_SECONDS`** = `DEFAULT_GAP_SECONDS`


## Functions

### `gap_splits(seconds: float, timeout: float = DEFAULT_GAP_SECONDS) -> bool`

### `intervals_connect(start: float, end: float, other_start: float, other_end: float) -> bool`

### `calendar_continuity_window(context: Mapping[str, Any]) -> tuple[datetime, datetime] | None`

Use the scheduled end; duration is only a fallback for older receipts.

### `calendar_continuity_identity(row: Mapping[str, Any]) -> tuple[str, str] | None`

An existing event id whose scheduled window still needs a server-side read.

### `continuation_timeout(row: Mapping[str, Any], timeout: float = DEFAULT_GAP_SECONDS) -> float`

A stored calendar identity extends silence only through its scheduled window.

The window never shortens the caller's ordinary or user-configured deadline.
No meeting-treatment eligibility gate: that gate controls summarization, not
capture ownership. Empty generations retain their ordinary deletion deadline.

### `resumable_continuation(row: Mapping[str, Any], *, source: str, device_id: str | None, arrival_at: datetime, timeout: int, language: str | None = None, allow_server_batch: bool = True) -> bool`

Unknown device is a partition, not permission to join another device.

## Internal functions

### `_utc_datetime(value: Any) -> datetime | None`
