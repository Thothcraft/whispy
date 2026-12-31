# `routers.focus_sessions`

<small>`routers/focus_sessions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/focus_sessions.py)</small>

Focus sessions — focus/distraction tracking and statistics.

## class `CreateFocusSessionRequest(BaseModel)`

- **`status`** = `str`
- **`app_or_site`** = `str`
- **`description`** = `str`
- **`message`** = `str | None`
- **`duration_seconds`** = `int | None`

## class `ScreenActivityRow(BaseModel)`

One captured screen-activity row. The desktop app owns the write shape and
adds fields over time, so unknown keys pass through rather than being dropped.

- **`model_config`** = `{'extra': 'allow'}`
- **`id`** = `str`
- **`timestamp`** = `Optional[str]`
- **`appName`** = `Optional[str]`
- **`windowTitle`** = `Optional[str]`

## class `ScreenActivityAppSummary(BaseModel)`

- **`count`** = `int`
- **`first_seen`** = `Optional[str]`
- **`last_seen`** = `Optional[str]`
- **`window_titles`** = `List[str]`

## class `ScreenActivitySummaryResponse(BaseModel)`

- **`apps`** = `Dict[str, ScreenActivityAppSummary]`
- **`total_screenshots`** = `int`
- **`coverage`** = `Optional[ScreenActivityCoverage]`

## Functions

### `create_focus_session(request: CreateFocusSessionRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/focus-sessions', tags=['focus-sessions'], response_model=FocusSession)`

### `get_focus_sessions(limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), date: str | None = Query(None, pattern='^\\d{4}-\\d{2}-\\d{2}$'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/focus-sessions', tags=['focus-sessions'], response_model=list[FocusSession])`

### `delete_focus_session(session_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/focus-sessions/{session_id}', tags=['focus-sessions'], response_model=StatusResponse)`

### `get_focus_stats(date: str | None = Query(None, pattern='^\\d{4}-\\d{2}-\\d{2}$'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/focus-stats', tags=['focus-sessions'], response_model=FocusStats)`

### `list_screen_activity(date: str | None = Query(None, pattern='^\\d{4}-\\d{2}-\\d{2}$'), app_filter: str | None = Query(None, max_length=500), limit: int = Query(500, ge=1, le=5000), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/screen-activity', tags=['screen-activity'], response_model=List[ScreenActivityRow])`

List the user's captured screen-activity rows, optionally filtered to a single day and/or app.

The rows are captured by the desktop app and only ever read back internally (MCP); this
exposes them to the user's own first-party client. A bad date is rejected with 422.

### `screen_activity_summary(date: str | None = Query(None, pattern='^\\d{4}-\\d{2}-\\d{2}$'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/screen-activity/summary', tags=['screen-activity'], response_model=ScreenActivitySummaryResponse)`

Aggregated per-app screen-activity summary (screenshots per app, first/last seen).

The desktop app captures screen-activity but it was only ever read back internally (MCP);
this exposes the aggregated view to the user's own first-party client. A bad date is 422.
