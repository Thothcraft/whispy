# `database.calendar_meetings`

<small>`database/calendar_meetings.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/calendar_meetings.py)</small>

**`T`** = `TypeVar('T')`


## Functions

### `create_meeting(uid: str, meeting_data: Dict[str, Any]) -> str`

Create or idempotently upsert a calendar meeting in Firestore.
Returns the deterministic Firestore document ID.

NOTE: Times should already be in UTC before calling this function.

### `update_meeting(uid: str, meeting_id: str, meeting_data: Dict[str, Any]) -> None`

Update an existing calendar meeting.

NOTE: Times should already be in UTC before calling this function.

### `get_meeting(uid: str, meeting_id: str) -> Optional[Dict[str, Any]]`

Get a calendar meeting by its Firestore document ID

### `get_meeting_id_by_calendar_event(uid: str, calendar_event_id: str, calendar_source: str) -> Optional[str]`

Find a meeting by its external calendar event ID and source.
Returns the Firestore document ID if found, None otherwise.

### `list_meetings(uid: str, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, limit: int = 50) -> List[Dict[str, Any]]`

List calendar meetings, optionally filtered by date range, sorted by start_time descending.

### `delete_meeting(uid: str, meeting_id: str) -> None`

Delete a calendar meeting

### `delete_old_meetings(uid: str, before_date: datetime) -> int`

Delete meetings that ended before a certain date. Returns the number of meetings deleted.

### `get_meetings_in_time_range(uid: str, start_time: datetime, end_time: datetime) -> List[Dict[str, Any]]`

Find meetings that overlap with the given time range, sorted by start_time ascending.

## Internal functions

### `_typed_transactional(func: Callable[..., T]) -> Callable[..., T]`

Wrap @transactional preserving the wrapped function's typed signature.

google-cloud-firestore's @transactional decorator surfaces as partially
unknown under strict Pyright (no stubs); this thin wrapper keeps the typed
call site while delegating runtime behavior to the SDK decorator.

### `_get_meetings_collection(uid: str) -> Any`

Get user's meetings collection reference

### `_upsert_meeting_transaction(transaction: Any, doc_ref: Any, meeting_data: Dict[str, Any], now: datetime) -> None`

`@_typed_transactional`

Upsert a natural-key meeting while preserving first-created metadata.

### `_to_utc(dt: datetime) -> datetime`
