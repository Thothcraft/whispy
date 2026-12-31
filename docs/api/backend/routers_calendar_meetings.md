# `routers.calendar_meetings`

<small>`routers/calendar_meetings.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/calendar_meetings.py)</small>

## class `StoreMeetingRequest(BaseModel)`

Request to store/update a calendar meeting

- **`calendar_event_id`** = `str`
- **`calendar_source`** = `str`
- **`title`** = `str`
- **`start_time`** = `datetime`
- **`end_time`** = `datetime`
- **`platform`** = `Optional[str]`
- **`meeting_link`** = `Optional[str]`
- **`participants`** = `List[MeetingParticipant]`
- **`notes`** = `Optional[str]`
- **`participant_sources`** = `Optional[MeetingParticipantSources]`

### `discard_client_provenance(cls, value)`

`@field_validator('participant_sources', mode='before')` `@classmethod`

## class `StoreMeetingResponse(BaseModel)`

Response after storing a meeting

- **`meeting_id`** = `str`
- **`calendar_event_id`** = `str`
- **`message`** = `str`

## Functions

### `store_calendar_meeting(request: StoreMeetingRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/calendar/meetings', response_model=StoreMeetingResponse, tags=['calendar'])`

Store or update a calendar meeting in Firestore.
If a meeting with the same calendar_event_id and calendar_source exists, it will be updated.

### `get_calendar_meeting(meeting_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/calendar/meetings/{meeting_id}', response_model=CalendarMeetingContext, tags=['calendar'])`

Get a calendar meeting by its Firestore document ID

### `list_calendar_meetings(uid: str = Depends(auth.get_current_user_uid), start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, limit: CalendarMeetingsLimit = 50)`

`@router.get('/v1/calendar/meetings', response_model=List[CalendarMeetingContext], tags=['calendar'])`

List calendar meetings within a date range

## Internal functions

### `_to_utc(dt: datetime) -> datetime`
