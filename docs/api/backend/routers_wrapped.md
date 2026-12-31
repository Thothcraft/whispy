# `routers.wrapped`

<small>`routers/wrapped.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/wrapped.py)</small>

Wrapped 2025 API endpoints.

Provides generation and retrieval of yearly recap data.

## class `WrappedStatusResponse(BaseModel)`

- **`status`** = `str`
- **`year`** = `int`
- **`result`** = `Optional[Dict[str, Any]]`
- **`error`** = `Optional[str]`
- **`progress`** = `Optional[Dict[str, Any]]`

## class `GenerateWrappedResponse(BaseModel)`

- **`status`** = `str`
- **`message`** = `str`

## Functions

### `get_wrapped_status(year: int, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/wrapped/{year}', response_model=WrappedStatusResponse, tags=['wrapped'])`

Get the status and result of wrapped generation for a given year.

Returns:
    - status: not_generated, processing, done, or error
    - result: The wrapped payload (only when status=done)
    - error: Error message (only when status=error)
    - progress: Progress info (only when status=processing)

### `generate_wrapped(year: int, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'wrapped:generate')))`

`@router.post('/v1/wrapped/{year}/generate', response_model=GenerateWrappedResponse, tags=['wrapped'])`

Start wrapped generation for a given year.

This is idempotent:
- If already done: returns done status (no regeneration in v1)
- If already processing: returns processing status
- If error or not generated: starts generation
- If processing but stuck (no heartbeat for 15 min): restarts generation

## Internal functions

### `_run_wrapped_generation(uid: str, year: int)`

Run wrapped generation in background executor.
