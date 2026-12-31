# `utils.retrieval.google_calendar_selection`

<small>`utils/retrieval/google_calendar_selection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/google_calendar_selection.py)</small>

One Google calendar catalog/selection and calendar-qualified event identity.

**`BASE`** = `'https://www.googleapis.com/calendar/v3'`

**`MAX_SELECTED`** = `25`

**`MAX_CATALOG_PAGES`** = `20`

**`EVENT_PREFIX`** = `'omi-gcal:'`


## Functions

### `async readable_calendars(access_token: str) -> tuple[str, list[dict[str, Any]]]`

Read every catalog page, including hidden readable calendars; never persist credentials.

### `selected_ids(selections: dict, primary: str) -> list[str]`

### `async catalog(uid: str, access_token: str) -> dict[str, Any]`

### `async read_ids(uid: str, access_token: str, selections: dict | None = None, on_degraded: Callable[[], None] | None = None) -> list[str]`

### `event_reference(calendar_id: str, event_id: str) -> str`

### `event_path(reference: str) -> str`
