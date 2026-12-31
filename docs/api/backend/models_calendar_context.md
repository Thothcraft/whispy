# `models.calendar_context`

<small>`models/calendar_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/calendar_context.py)</small>

## class `MeetingParticipant(BaseModel)`

Represents a participant in a calendar meeting

- **`name`** = `Optional[str]`
- **`email`** = `Optional[str]`

## class `MeetingParticipantSources(BaseModel)`

Source sets, not attendance: None means that source was not supplied.

- **`expected_calendar`** = `Optional[List[MeetingParticipant]]`
- **`observed_screen_listing`** = `Optional[List[MeetingParticipant]]`
- **`observed_call_tiles`** = `Optional[List[MeetingParticipant]]`

### `names_only(cls, value)`

`@field_validator('observed_call_tiles')` `@classmethod`

### `serialize_tiles(self, value)`

`@field_serializer('observed_call_tiles')`

## class `CalendarMeetingContext(BaseModel)`

Calendar meeting metadata to provide context for conversation processing

- **`calendar_event_id`** = `str`
- **`title`** = `str`
- **`participants`** = `List[MeetingParticipant]`
- **`platform`** = `Optional[str]`
- **`meeting_link`** = `Optional[str]`
- **`start_time`** = `datetime`
- **`duration_minutes`** = `int`
- **`notes`** = `Optional[str]`
- **`calendar_source`** = `Optional[str]`
- **`participant_sources`** = `Optional[MeetingParticipantSources]`

### `strip_client_provenance(cls, value)`

`@classmethod`

### `to_storage_dict(self) -> dict[str, Any]`

The stored shape under ``external_data['calendar_meeting_context']``.

Hand-built rather than a model dump: the conversation trust-boundary
guard keys on dump call sites, and a storage write for meeting metadata
must not silently sweep up fields added to the model later.

### `without_tile_provenance(self) -> 'CalendarMeetingContext'`

### `participants_by_source(self) -> MeetingParticipantSources`

### `from_records(cls, records: List[dict[str, Any]], on_error: Optional[Callable[[dict[str, Any], Exception], None]] = None) -> List['CalendarMeetingContext']`

`@classmethod`

Build a list of contexts from raw stored records, skipping any that fail
validation so a single malformed meeting cannot hide all of a user's meetings.
`on_error(record, exception)`, when provided, is called for each skipped record.

**Internal methods**

### `_participant_sources_storage_dict(self) -> Optional[dict[str, Any]]`

## class `DevCalendarMeetingContext(BaseModel)`

Calendar meeting a developer-API caller attaches to a conversation it uploads

- **`model_config`** = `ConfigDict(title='CreateConversationCalendarMeeting')`
- **`calendar_event_id`** = `str`
- **`title`** = `str`
- **`participants`** = `List[MeetingParticipant]`
- **`platform`** = `Optional[str]`
- **`meeting_link`** = `Optional[str]`
- **`start_time`** = `datetime`
- **`duration_minutes`** = `int`
- **`notes`** = `Optional[str]`

### `to_context(self) -> CalendarMeetingContext`
