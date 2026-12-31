# `utils.conversations.calendar_linking`

<small>`utils/conversations/calendar_linking.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/calendar_linking.py)</small>

Calendar event linking for conversations.

Detects and links conversations to Google Calendar events when they overlap in time.

**`MIN_OVERLAP_SECONDS`** = `10`

**`MIN_OVERLAP_PERCENTAGE`** = `0.5`

**`MAX_CAPTURE_GAP_EVENT_SECONDS`** = `8 * 60 * 60`


## Functions

### `event_attendance_excluded(event: Dict[str, Any]) -> bool`

True when the event is cancelled, or the authorized user declined it.

Google Calendar keeps cancelled instances and events the user answered "No"
to in the primary feed; neither proves the user was in a meeting, so neither
may keep a discarded conversation or surface as a capture gap.

### `select_overlapping_calendar_event(events: List[Dict[str, Any]], conversation_start: datetime, conversation_end: datetime, *, require_accepted: bool = False) -> Optional[Dict[str, Any]]`

Pick the Google Calendar event that best overlaps the conversation window.

Pure on the raw Google event payloads so the matching rules are testable
without a live provider. An overlap must be at least ``MIN_OVERLAP_SECONDS``
long and cover ``MIN_OVERLAP_PERCENTAGE`` of either the event or the
conversation — the OR is deliberate: a short recording wholly inside a long
meeting matches through conversation coverage. With ``require_accepted`` the
same rules apply but cancelled events and events the user declined are
skipped (the discard-override path); the auto-link path keeps its current
behavior of matching any overlapping event.

### `select_capture_gaps(events: List[Dict[str, Any]], conversations: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

Confirmed, timed calendar events with no overlapping kept conversation.

The capture-gap surface (SCA-381): honesty about what was booked but never
recorded, without minting conversation documents. An event qualifies when it
is confirmed (not cancelled, not tentative, not declined by the user), has
timed bounds no longer than ``MAX_CAPTURE_GAP_EVENT_SECONDS`` (all-day
blocks parse to midnight bounds and exceed the ceiling), and no
non-discarded conversation overlaps it by at least ``MIN_OVERLAP_SECONDS``
— the same floor the linker applies, so a sub-10s blip is not "capture".

### `async get_overlapping_calendar_event(uid: str, conversation_start: datetime, conversation_end: datetime, *, require_accepted: bool = False) -> Optional[CalendarEventLink]`

Find a Google Calendar event that overlaps with the conversation timeframe.

Args:
    uid: User ID
    conversation_start: When the conversation started
    conversation_end: When the conversation ended
    require_accepted: Skip cancelled events and events the user declined
        (used by the discard override; auto-link keeps matching any event)

Returns:
    CalendarEventLink if a matching event is found, None otherwise
(disconnected calendar, missing token, and provider errors all return None)

### `async write_conversation_link_to_calendar_event(uid: str, event_id: str, conversation_id: str) -> None`

Write the conversation link into the Google Calendar event description.

Appends a share URL for the conversation to the event description.
Silently no-ops on any error — linking the conversation to the event is the primary
action; failing to write the description link should not block the caller.

## Internal functions

### `_as_utc(value) -> Optional[datetime]`
