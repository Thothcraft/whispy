# `services.users.data_export_response`

<small>`services/users/data_export_response.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/users/data_export_response.py)</small>

ASGI response for user-data exports with disconnect-driven cancellation.

Starlette's ``StreamingResponse`` only listens for ``http.disconnect`` under
ASGI specs below 2.4, and iterating a synchronous generator through a thread
pool gives no deterministic way to close it mid-flight. A portability export
runs real Firestore reads per chunk, so a client that disconnects must stop
further reads and close the source — otherwise the worker keeps walking the
user's collections after nobody is listening.

The disconnect listener runs in an anyio task group for every ASGI spec
version, sets the read context's cancellation event before cancelling the
group, and the body loop shields the per-``next()`` worker call so an in-flight
read always settles before the source is closed. ``close()`` is never invoked
concurrently with ``next()``.

**`_END`** = `object()`


## class `DataExportStreamingResponse(StreamingResponse)`

StreamingResponse driving a sync export iterator with disconnect cancellation.

### `__init__(self, uid: str, *, iterator_factory: Callable[..., Iterator[str]], status_code: int = 200, headers: Optional[dict] = None, media_type: str = 'application/json') -> None`

### `async __call__(self, scope: Scope, receive: Receive, send: Send) -> None`

**Internal methods**

### `_next_chunk(self)`

### `_close_source(self) -> None`

### `async _stream_body(self, send: Send) -> None`
