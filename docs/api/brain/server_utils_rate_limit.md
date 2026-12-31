# `server.utils.rate_limit`

<small>`server/utils/rate_limit.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/utils/rate_limit.py)</small>

Lightweight in-memory rate limiting for sensitive endpoints.

Fixed-window counter keyed by (bucket, client key). Suitable for a
single-process deployment; swap for Redis-backed limiting if Brain ever
runs multiple workers.

**`_LOCK`** = `threading.Lock()`


## Functions

### `hit(bucket: str, key: str, max_attempts: int, window_seconds: int) -> bool`

Record a hit; return True if within limit, False if exceeded.

### `rate_limit(bucket: str, max_attempts: int, window_seconds: int, key_fn: Optional[Callable[[Request], str]] = None) -> Callable`

FastAPI dependency factory enforcing a fixed-window rate limit.

Usage::

    @router.post("/token")
    async def login(..., _=Depends(rate_limit("auth", 10, 60))):

## Internal functions

### `_client_key(request: Request) -> str`
