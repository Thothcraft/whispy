# `routers.advice`

<small>`routers/advice.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/advice.py)</small>

Advice — proactive coaching items.

## class `CreateAdviceRequest(BaseModel)`

- **`content`** = `str`
- **`category`** = `str | None`
- **`reasoning`** = `str | None`
- **`source_app`** = `str | None`
- **`confidence`** = `float`
- **`context_summary`** = `str | None`
- **`current_activity`** = `str | None`

## class `UpdateAdviceRequest(BaseModel)`

- **`is_read`** = `bool | None`
- **`is_dismissed`** = `bool | None`

## Functions

### `create_advice(request: CreateAdviceRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/advice', tags=['advice'], response_model=Advice)`

### `get_advice(limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), category: str | None = Query(None), include_dismissed: bool = Query(False), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/advice', tags=['advice'], response_model=list[Advice])`

### `update_advice(advice_id: str, request: UpdateAdviceRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/advice/{advice_id}', tags=['advice'], response_model=Advice)`

### `delete_advice(advice_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/advice/{advice_id}', tags=['advice'], response_model=StatusResponse)`

### `mark_all_advice_read(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/advice/mark-all-read', tags=['advice'], response_model=StatusResponse)`

## Internal functions

### `_require_advice_id(advice_id: str) -> str`

Classify a blank path coordinate as a bad request before it reaches the data layer.

``/v1/advice/{advice_id}`` carrying only whitespace is a caller bug, not a lookup:
Firestore accepts the string as a document id and the read simply misses, so the route
answered 404 (PATCH) or 200 (DELETE) for what the caller meant as "no id at all".

### `_log_database_failure(action: str, uid: str, error: Exception) -> None`

Log a data-layer failure server-side, masking anything token- or PII-shaped.

The client only ever receives a fixed message: raw exception text names Firestore and
provider internals and can echo stored document contents, so it stays in the log.

### `_safe_advice_responses(items: list[Advice] | list[dict], uid: str) -> list[Advice]`

Build validated Advice objects from raw records, dropping any malformed or legacy
rows so a single bad document cannot 500 the whole list endpoint (mirrors the defensive
deserialization pattern in calendar_meetings and action_items).
