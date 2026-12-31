# `routers.listen.persistence`

<small>`routers/listen/persistence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/persistence.py)</small>

Executor-backed synchronous storage boundary for live listen sessions.

## class `ListenPersistence`

Run Firestore/Redis-backed operations without blocking the WS event loop.

Database modules in this repository expose synchronous functions.  Session
components receive this small boundary instead of importing those modules,
making the async/offload contract both explicit and easy to fake in tests.

### `async call(self, function: Callable[..., Any], *args: Any, **kwargs: Any) -> Any`
