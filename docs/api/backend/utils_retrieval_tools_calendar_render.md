# `utils.retrieval.tools.calendar_render`

<small>`utils/retrieval/tools/calendar_render.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/calendar_render.py)</small>

Model-facing rendering of Google Calendar events for the chat calendar tools.

Kept apart from calendar_tools.py (API access and tool entry points) so event text
formatting, untrusted-content fencing and all-day date handling live in one place.

## Functions

### `all_day_date(value: Any, clock: DisplayClock) -> Optional[Tuple[date, str]]`

Interpret a Calendar all-day date in the user's calendar zone, not UTC midnight.

### `render_calendar_event(event: Dict[str, Any], index: int, clock: DisplayClock) -> str`

Format one event, fencing text supplied by event owners and attendees.
