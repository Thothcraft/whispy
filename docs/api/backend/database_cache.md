# `database.cache`

<small>`database/cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cache.py)</small>

Global cache instances for in-memory caching.

Uses lazy initialization - caches are created on first access.
Cleanup is handled automatically via atexit.

## Functions

### `get_memory_cache() -> InMemoryCacheManager`

Get the global memory cache instance (lazy init).

### `get_pubsub_manager() -> RedisPubSubManager`

Get the global pub/sub manager instance (lazy init).

## Internal functions

### `_invalidate_keys(keys: List[str]) -> None`

Delete each key from the memory cache (pub/sub callback).

### `_ensure_initialized() -> None`

Initialize caches on first access.

### `_shutdown() -> None`

Cleanup on process exit.
