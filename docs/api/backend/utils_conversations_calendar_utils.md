# `utils.conversations.calendar_utils`

<small>`utils/conversations/calendar_utils.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/calendar_utils.py)</small>

Shared helpers for parsing Google Calendar API event payloads.

## Functions

### `parse_event_times(event: Dict[str, Any]) -> Tuple[Optional[datetime], Optional[datetime]]`

Parse start and end times from a Google Calendar event dict.

Handles both dateTime (specific time) and date (all-day) formats.
Returns (None, None) if parsing fails. Always returns timezone-aware UTC
datetimes — a floating-time or ICS-imported event's dateTime has no UTC
offset, and callers compare the result against timezone-aware bounds.

### `extract_attendees(event: Dict[str, Any]) -> Tuple[List[str], List[str]]`

Extract attendee display names and emails from a Google Calendar event dict.

Skips the calendar owner's own entry (self=True).
Returns (display_names, emails).
