# `models.calendar_mutation`

<small>`models/calendar_mutation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/calendar_mutation.py)</small>

## class `CalendarMutationResult`

Decorators: `dataclass`

- **`succeeded`** = `list[CalendarEvent]`
- **`failed`** = `list[tuple[str, str]]`

## Functions

### `event_title(event: CalendarEvent) -> str`

### `format_deleted_calendar_events(result: CalendarMutationResult) -> str`
