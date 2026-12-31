# `routers.desktop_task_gate`

<small>`routers/desktop_task_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/desktop_task_gate.py)</small>

OCR-only admission; pixels continue through the existing desktop Gemini proxy.

## class `ScreenTaskGateRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`ocr_text`** = `str`
- **`user_context`** = `str`
- **`app_name`** = `str`
- **`related_tasks`** = `list[Annotated[str, Field(max_length=576)]]`

## class `ScreenTaskGateResponse(BaseModel)`

- **`should_extract`** = `bool`
- **`gate_outcome`** = `Literal['passed', 'rejected', 'fail_open']`
- **`audit_sample`** = `bool`

## class `ScreenTaskAdmissionResponse(BaseModel)`

- **`enabled`** = `bool`
- **`lease_seconds`** = `int`

## Functions

### `async screen_task_gate(body: ScreenTaskGateRequest, request: Request, uid: str = Depends(get_current_user_uid)) -> ScreenTaskGateResponse`

`@router.post('/v1/screen-task/gate', response_model=ScreenTaskGateResponse)`

### `screen_task_admission(request: Request, uid: str = Depends(get_current_user_uid)) -> ScreenTaskAdmissionResponse`

`@router.get('/v1/screen-task/admission', response_model=ScreenTaskAdmissionResponse)`
