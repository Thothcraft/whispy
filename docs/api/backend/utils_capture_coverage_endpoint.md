# `utils.capture.coverage_endpoint`

<small>`utils/capture/coverage_endpoint.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/coverage_endpoint.py)</small>

Authenticated, bounded and rate-limited read of committed capture coverage.

## Functions

### `async get_capture_coverage(capture_root: str = Query(..., min_length=1, max_length=256), start: list[int] = Query(..., min_length=1, max_length=32), end: list[int] = Query(..., min_length=1, max_length=32), channel: str = Query('default', min_length=1, max_length=256), clock_epoch: str = Query('default', min_length=1, max_length=256), device_id: str | None = Query(None, min_length=1, max_length=256), recording_session_id: str | None = Query(None, min_length=1, max_length=256), uid: str = Depends(auth.get_current_user_uid)) -> AdmitResult`

`@router.get('/v2/capture-coverage', response_model=AdmitResult)`

## Internal functions

### `_limit(uid)`
