# `models.focus_session`

<small>`models/focus_session.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/focus_session.py)</small>

Focus sessions — focus/distraction tracking and statistics.

Response wire shapes for /v1/focus-sessions* and /v1/focus-stats. Source of
truth for the focus-session response schema; routers/database construct dicts
matching these fields.

Collection: users/{uid}/focus_sessions.

## class `FocusSession(BaseModel)`

A single focus/distraction session record.

- **`id`** = `str`
- **`status`** = `str`
- **`app_or_site`** = `str`
- **`description`** = `str`
- **`message`** = `Optional[str]`
- **`created_at`** = `datetime`
- **`duration_seconds`** = `Optional[int]`

### `deserialize_many_safe(cls, records: Iterable[Any], on_error: Optional[Callable[[Any, Exception], None]] = None) -> List['FocusSession']`

`@classmethod`

Build FocusSession objects from raw stored records, skipping any that fail
validation so one malformed, non-dict, or legacy document cannot cause FastAPI
ResponseValidationError (HTTP 500) for the user.

## class `FocusDistraction(BaseModel)`

One entry in the top-distractions breakdown of /v1/focus-stats.

- **`app_or_site`** = `str`
- **`total_seconds`** = `int`
- **`count`** = `int`

## class `FocusStats(BaseModel)`

Aggregated focus statistics returned by /v1/focus-stats.

- **`date`** = `str`
- **`focused_minutes`** = `int`
- **`distracted_minutes`** = `int`
- **`session_count`** = `int`
- **`focused_count`** = `int`
- **`distracted_count`** = `int`
- **`top_distractions`** = `list[FocusDistraction]`
