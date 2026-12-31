# `models.sync_contract`

<small>`models/sync_contract.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/sync_contract.py)</small>

OpenAPI response contracts for the asynchronous local-file sync route.

**`SYNC_LOCAL_FILES_V2_RESPONSES`** = `{409: {'model': SyncContentInProgressResponse, 'description': 'The same audio is already processing; follow its owner wh`


## class `SyncRequestValidationErrorResponse(BaseModel)`

FastAPI's multipart/request validation shape for sync input failures.

- **`detail`** = `list[dict[str, object]]`

## class `SyncRecoveryWindowExceededResponse(BaseModel)`

- **`code`** = `str`
- **`detail`** = `str`
- **`lane`** = `str | None`

## class `SyncContentInProgressResponse(BaseModel)`

A duplicate upload follows its live owner; older servers omit hints.

- **`code`** = `str`
- **`detail`** = `str`
- **`job_id`** = `str | None`
- **`poll_after_ms`** = `int | None`
