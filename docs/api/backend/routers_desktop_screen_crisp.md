# `routers.desktop_screen_crisp`

<small>`routers/desktop_screen_crisp.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/desktop_screen_crisp.py)</small>

## class `ScreenActivityRow(BaseModel)`

- **`model_config`** = `ConfigDict(populate_by_name=True)`
- **`id`** = `int`
- **`timestamp`** = `str`
- **`app_name`** = `str`
- **`window_title`** = `str`
- **`ocr_text`** = `str`
- **`device_name`** = `str | None`
- **`client_device_id`** = `str | None`
- **`embedding`** = `list[float] | None`
- **`capture_eligible`** = `bool`

### `canonicalize_timestamp(cls, value: str) -> str`

`@field_validator('timestamp')` `@classmethod`

### `storage_id(self) -> str`

## class `ScreenActivitySyncRequest(BaseModel)`

- **`account_generation`** = `int`
- **`device_retention_seconds`** = `int | None`
- **`rows`** = `list[ScreenActivityRow]`

## class `FrameRequestDelivery(BaseModel)`

Metadata-only queue item delivered to the owning desktop device.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`request_id`** = `str`
- **`device_id`** = `str`
- **`account_generation`** = `int`
- **`conversation_id`** = `str | None`
- **`screenshot_id`** = `str | None`
- **`state`** = `str`
- **`expires_at`** = `str`

## class `ScreenActivitySyncResponse(BaseModel)`

Additive sync response; old clients decode the two required fields.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`synced`** = `int`
- **`last_id`** = `int`
- **`frame_requests`** = `list[FrameRequestDelivery] | None`

## Functions

### `async sync_screen_activity(request: ScreenActivitySyncRequest, uid: str = Depends(_authorized_desktop_user)) -> ScreenActivitySyncResponse`

`@router.post('/v1/screen-activity/sync', response_model=ScreenActivitySyncResponse, response_model_exclude_none=True)`

## Internal functions

### `async _timed_phase(phase_ms: dict[str, int], name: str, work: Awaitable[Any]) -> Any`

### `async _authorized_desktop_user(uid: str = Depends(with_rate_limit(get_current_user_uid, 'screen_activity:sync'))) -> str`

### `_parity_screen_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]`

Keep screen capture text-only and bounded; never retain embeddings/video.
