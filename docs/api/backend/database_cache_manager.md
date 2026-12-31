# `database.cache_manager`

<small>`database/cache_manager.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cache_manager.py)</small>

In-memory LRU cache manager for reducing Redis egress costs.

This module provides a thread-safe in-memory cache with:
- LRU eviction when memory limit reached
- Per-entry TTL support
- Memory usage tracking
- Thread-safe operations

## class `CacheEntry`

Represents a cache entry with metadata.

Decorators: `dataclass`

- **`data`** = `Any`
- **`timestamp`** = `float`
- **`size_bytes`** = `int`
- **`ttl`** = `int`

## class `InMemoryCacheManager`

Thread-safe LRU in-memory cache with size-based eviction.

Features:
- LRU eviction when memory limit reached
- Per-entry TTL support
- Memory usage tracking
- Thread-safe operations

Example:
    cache = InMemoryCacheManager(max_memory_mb=100)
    cache.set('key', {'data': 'value'}, ttl=30)
    data = cache.get('key')  # Returns {'data': 'value'} if not expired

### `__init__(self, max_memory_mb: int = 100)`

Initialize cache manager.

Args:
    max_memory_mb: Maximum memory in MB for cache (default: 100MB)

### `get(self, key: str) -> Optional[Any]`

Get cache entry if exists and not expired.

Args:
    key: Cache key

Returns:
    Cached data if exists and not expired, None otherwise

### `get_or_fetch(self, key: str, fetch_fn: Callable[[], Any], ttl: int = 30) -> Any`

Get from cache or fetch with singleflight pattern.

Only ONE concurrent request will call fetch_fn, others wait.
This prevents the thundering herd problem.

Args:
    key: Cache key
    fetch_fn: Function to call if cache miss (should return data)
    ttl: Time to live in seconds (default: 30)

Returns:
    Cached or fetched data

### `set(self, key: str, data: Any, ttl: int = 30)`

Set cache entry with automatic eviction if needed.

Args:
    key: Cache key
    data: Data to cache
    ttl: Time to live in seconds (default: 30)

### `delete(self, key: str)`

Delete cache entry.

Args:
    key: Cache key

### `clear(self)`

Clear all cache entries.

### `get_stats(self) -> dict[str, Any]`

Get cache statistics.

Returns:
    Dictionary with cache stats

**Internal methods**

### `_delete_locked(self, key: str)`

Internal delete (assumes lock is held).

Args:
    key: Cache key

### `_evict_if_needed(self, required_bytes: int) -> None`

Evict LRU entries until space available.

Args:
    required_bytes: Bytes needed for new entry

### `_calculate_size(self, obj: Any) -> int`

Estimate object size in bytes.

Args:
    obj: Object to measure

Returns:
    Estimated size in bytes
