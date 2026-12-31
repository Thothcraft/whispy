# `routers.google_calendar`

<small>`routers/google_calendar.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/google_calendar.py)</small>

Google Calendar integration endpoints.

Provides endpoints for listing Google Calendar events for the event picker UI
and surfacing capture gaps (booked meetings with no recorded conversation).

**`CAPTURE_GAPS_MAX_WINDOW`** = `timedelta(days=31)`

**`CAPTURE_GAPS_MAX_EVENTS`** = `250`

**`CAPTURE_GAPS_MAX_CONVERSATIONS`** = `500`

**`CAPTURE_GAPS_CONVERSATION_PAD`** = `timedelta(hours=24)`


## class `ReadableCalendar(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`
- **`primary`** = `bool`
- **`available`** = `bool`

## class `CalendarSelection(BaseModel)`

- **`account_id`** = `str`
- **`calendars`** = `List[ReadableCalendar]`
- **`selected_ids`** = `List[str]`
- **`write_calendar_id`** = `str`

## class `CalendarSelectionUpdate(BaseModel)`

- **`account_id`** = `str`
- **`selected_ids`** = `List[Annotated[str, Field(min_length=1, max_length=1024)]]`

## class `GoogleCalendarEvent(BaseModel)`

Response model for a Google Calendar event.

- **`event_id`** = `str`
- **`title`** = `str`
- **`attendees`** = `List[str]`
- **`attendee_emails`** = `List[str]`
- **`start_time`** = `datetime`
- **`end_time`** = `datetime`
- **`html_link`** = `Optional[str]`
- **`location`** = `str`
- **`description`** = `str`
- **`all_day`** = `bool`

## class `CalendarCaptureGap(BaseModel)`

An accepted calendar event with no overlapping kept conversation.

- **`event_id`** = `str`
- **`title`** = `str`
- **`start_time`** = `datetime`
- **`end_time`** = `datetime`
- **`status`** = `str`
- **`coverage`** = `str`

## Functions

### `async list_readable_google_calendars(uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'google_calendar:selection')))`

`@router.get('/v1/calendar/google/calendars', response_model=CalendarSelection, tags=['google_calendar'])`

### `async save_google_calendar_selection(request: CalendarSelectionUpdate, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'google_calendar:selection')))`

`@router.put('/v1/calendar/google/calendars', response_model=CalendarSelection, tags=['google_calendar'])`

### `async list_google_calendar_events(time_min: Optional[datetime] = Query(None, description='Minimum time for events (ISO format)'), time_max: Optional[datetime] = Query(None, description='Maximum time for events (ISO format)'), q: Optional[str] = Query(None, description='Search query to filter events'), max_results: int = Query(20, ge=1, le=500, description='Maximum number of events to return'), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'), x_app_version: Optional[str] = Header(None, alias='X-App-Version'), x_app_build: Optional[str] = Header(None, alias='X-App-Build'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/calendar/google/events', response_model=List[GoogleCalendarEvent], tags=['google_calendar'])`

List Google Calendar events within a time range.

Used by the event picker UI when manually linking a conversation to a calendar event.

### `async get_calendar_capture_gaps(start: datetime = Query(..., description='Window start (ISO format, inclusive)'), end: datetime = Query(..., description='Window end (ISO format, inclusive)'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/calendar/capture-gaps', response_model=List[CalendarCaptureGap], tags=['google_calendar'])`

Accepted calendar events in [start, end] with no overlapping non-discarded conversation.

The honesty surface for the Conversations list (SCA-381): what was booked
but never recorded. Read-only against Google Calendar; it never creates or
mutates conversations. Declined, cancelled, tentative, and all-day / >8h
blocks are excluded by ``select_capture_gaps``.

## Internal functions

### `async _selection_catalog(uid: str) -> dict[str, Any]`

### `async _selection_catalog_with_refresh(uid: str) -> dict[str, Any]`

### `_get_google_calendar_token(uid: str) -> tuple[str, Dict[str, Any]]`

Get and validate Google Calendar access token for a user.

Returns (access_token, integration_dict).
Raises HTTPException if not connected or token missing.

### `_event_to_response(event: Dict[str, Any]) -> Optional[GoogleCalendarEvent]`

Convert a raw Google Calendar event to our response model.
