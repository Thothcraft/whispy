# `utils.llm.desktop_proxy_lifetime`

<small>`utils/llm/desktop_proxy_lifetime.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/desktop_proxy_lifetime.py)</small>

One route-entry budget, bounded uploads and cancellation-safe ASGI disconnects.

**`REQUEST_TIMEOUT_SECONDS`** = `90.0`

**`UPLOAD_TIMEOUT_SECONDS`** = `30.0`

**`UPLOAD_IDLE_SECONDS`** = `10.0`

**`MAX_BODY_BYTES`** = `5 * 1024 * 1024`

**`CANCEL_GRACE_SECONDS`** = `1.0`

**`T`** = `TypeVar('T')`


## class `ClientDisconnected(Exception)`

## class `UploadTimeout(Exception)`

## class `DeadlinedStreamingResponse(StreamingResponse)`

Supervise response iteration AND send/backpressure with the entry budget.

### `__init__(self, response: StreamingResponse, telemetry: Any) -> None`

### `async __call__(self, scope, receive, send) -> None`

## class `DesktopProxyDeadlineMiddleware`

Outermost Gemini-only ASGI owner, including BaseHTTPMiddleware sends.

### `__init__(self, app) -> None`

### `async __call__(self, scope, receive, send) -> None`

## Functions

### `async read_body(request: Request, *, max_bytes: int = MAX_BODY_BYTES) -> bytes`

### `async cancel_on_disconnect(request: Request, awaitable: Awaitable[T]) -> T`

### `deadline_response(telemetry: Any, *, outcome: str, status: int = 504) -> JSONResponse`

### `async run_request(request: Request, handler: Any, telemetry: Any)`

Include upload, dependencies, admission, provider and buffered response reads.

## Internal functions

### `async _wait_for_disconnect(request: Request) -> None`

### `_retain_cleanup(task: asyncio.Task) -> None`

### `async _drain(*tasks: asyncio.Task) -> bool`

### `_deadline_outcome(phase: str) -> str`

### `async _close_stream_after(task: asyncio.Task | None, iterator) -> None`

### `async _finish_stream(task: asyncio.Task | None, iterator) -> None`
