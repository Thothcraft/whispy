# `database.redis_pubsub`

<small>`database/redis_pubsub.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/redis_pubsub.py)</small>

Redis Pub/Sub manager for distributed cache invalidation.

This module provides a pub/sub system for synchronizing cache invalidation
across multiple backend instances in a distributed system.

## class `RedisPubSubManager`

Manages Redis pub/sub for distributed cache invalidation.

Features:
- Background subscription thread
- Automatic reconnection on failure
- Event-based callback system
- Graceful shutdown

Example:
    pubsub = RedisPubSubManager(redis_client)
    pubsub.register_callback('cache_key*', lambda keys: print(f"Invalidate {keys}"))
    pubsub.start()
    pubsub.publish_invalidation(['cache_key_1', 'cache_key_2'])
    pubsub.stop()

- **`CHANNEL`** = `'cache_invalidation'`
- **`RECONNECT_DELAY`** = `5`

### `__init__(self, redis_client: RedisClientT) -> None`

Initialize pub/sub manager.

Args:
    redis_client: Redis client instance

### `start(self) -> None`

Start the pub/sub subscription thread.

### `stop(self) -> None`

Stop the subscription and clean up.

### `register_callback(self, key_pattern: str, callback: Callable[[List[str]], None]) -> None`

Register a callback for cache invalidation events.

Args:
    key_pattern: Pattern to match cache keys (supports '*' wildcard at end)
    callback: Function to call with list of invalidated keys

### `publish_invalidation(self, keys: List[str]) -> None`

Publish cache invalidation event.

Args:
    keys: List of cache keys to invalidate

**Internal methods**

### `_subscribe_loop(self) -> None`

Background loop for receiving pub/sub messages.

### `_reconnect(self) -> None`

Attempt to reconnect to Redis pub/sub.

### `_handle_message(self, data: Any) -> None`

Handle incoming pub/sub message.

Args:
    data: Raw message data

### `_trigger_callbacks(self, keys: List[str]) -> None`

Trigger registered callbacks for invalidated keys.

Args:
    keys: List of invalidated keys
