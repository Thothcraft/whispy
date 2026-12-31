# `models.frame_request`

<small>`models/frame_request.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/frame_request.py)</small>

Wire contracts for the additive just-in-time screen-frame request queue.

The queue carries metadata only.  Pixels are uploaded by the owning desktop
device through the existing screen-sync path and are never accepted in this
API model or emitted as telemetry.

**`TERMINAL_FRAME_REQUEST_STATES`** = `frozenset({FrameRequestState.attached, FrameRequestState.offline, FrameRequestState.pruned, FrameRequestState.failed, Fr`


## class `FrameRequestState(str, Enum)`

- **`requested`** = `'requested'`
- **`claimed`** = `'claimed'`
- **`uploaded`** = `'uploaded'`
- **`attached`** = `'attached'`
- **`offline`** = `'offline'`
- **`pruned`** = `'pruned'`
- **`failed`** = `'failed'`
- **`expired`** = `'expired'`
- **`cancelled`** = `'cancelled'`

## class `FrameRequestCleanupState(str, Enum)`

External-pixel deletion state, independent of lifecycle terminality.

- **`not_required`** = `'not_required'`
- **`pending`** = `'pending'`
- **`failed`** = `'failed'`
- **`deleted`** = `'deleted'`
- **`permanent`** = `'permanent'`

## class `FrameRequest(BaseModel)`

Owner-scoped request and its auditable lifecycle state.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`request_id`** = `str`
- **`uid`** = `str`
- **`device_id`** = `str`
- **`account_generation`** = `int`
- **`dedupe_key`** = `str`
- **`dedupe_window`** = `int`
- **`attempt_number`** = `int`
- **`conversation_id`** = `str | None`
- **`screenshot_id`** = `str | None`
- **`state`** = `FrameRequestState`
- **`created_at`** = `datetime`
- **`expires_at`** = `datetime`
- **`claimed_at`** = `datetime | None`
- **`uploaded_at`** = `datetime | None`
- **`attached_at`** = `datetime | None`
- **`terminal_reason`** = `str | None`
- **`byte_count`** = `int`
- **`content_type`** = `str | None`
- **`storage_id`** = `str | None`
- **`cleanup_state`** = `FrameRequestCleanupState`
- **`cleanup_attempts`** = `int`
- **`cleanup_next_attempt_at`** = `datetime | None`

**Internal methods**

### `_strip_required_strings(cls, value: Any) -> str`

`@field_validator('uid', 'device_id', 'request_id', 'dedupe_key', mode='before')` `@classmethod`

### `_validate_request_id(cls, value: str) -> str`

`@field_validator('request_id')` `@classmethod`

### `_strip_optional_strings(cls, value: Any) -> str | None`

`@field_validator('conversation_id', 'screenshot_id', 'terminal_reason', 'content_type', 'storage_id', mode='before')` `@classmethod`

### `_validate_storage_id(cls, value: str | None) -> str | None`

`@field_validator('storage_id')` `@classmethod`

### `_normalize_datetime(cls, value: datetime | None) -> datetime | None`

`@field_validator('created_at', 'expires_at', 'claimed_at', 'uploaded_at', 'attached_at', 'cleanup_next_attempt_at')` `@classmethod`

### `_validate_lifecycle(self) -> FrameRequest`

`@model_validator(mode='after')`

## class `CreateFrameRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`device_id`** = `str`
- **`account_generation`** = `int`
- **`dedupe_key`** = `str`
- **`conversation_id`** = `str | None`
- **`screenshot_id`** = `str | None`
- **`requested_ttl_seconds`** = `int | None`

## class `FrameRequestStateUpdate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`state`** = `FrameRequestState`
- **`device_id`** = `str`
- **`account_generation`** = `int`
- **`terminal_reason`** = `str | None`
- **`storage_id`** = `str | None`
- **`byte_count`** = `int`
- **`content_type`** = `str | None`

**Internal methods**

### `_validate_storage_id(cls, value: str | None) -> str | None`

`@field_validator('storage_id')` `@classmethod`

## class `FrameRequestPromotion(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`device_id`** = `str`
- **`account_generation`** = `int`
- **`conversation_id`** = `str`

## class `FrameRequestEnvelope(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`request`** = `FrameRequest`
- **`deduplicated`** = `bool`

## class `FrameRequestBatch(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`requests`** = `list[FrameRequest]`
