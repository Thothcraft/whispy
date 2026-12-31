# `utils.translation_core.cache`

<small>`utils/translation_core/cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_core/cache.py)</small>

Single cache policy shared by whole-text and sentence translation.

## class `CachedTranslation`

Decorators: `dataclass(frozen=True)`

- **`text`** = `str`
- **`detected_language`** = `str`

## class `PersistentTranslationStore(Protocol)`

### `get(self, fingerprint: str, target_language: str) -> CachedTranslation | None`

### `put(self, fingerprint: str, target_language: str, value: CachedTranslation, ttl_seconds: int) -> None`

### `is_negative(self, fingerprint: str, target_language: str) -> bool`

### `put_negative(self, fingerprint: str, target_language: str, ttl_seconds: int) -> None`

## class `RedisTranslationStore`

Lazy Redis adapter; importing translation never constructs a client.

### `__init__(self, client_factory: Callable[[], Any] | None = None) -> None`

### `get(self, fingerprint: str, target_language: str) -> CachedTranslation | None`

### `put(self, fingerprint: str, target_language: str, value: CachedTranslation, ttl_seconds: int) -> None`

### `is_negative(self, fingerprint: str, target_language: str) -> bool`

### `put_negative(self, fingerprint: str, target_language: str, ttl_seconds: int) -> None`

**Internal methods**

### `_get_configured_client(self) -> Any | None`

### `_get_client(self) -> Any`

## class `TranslationCache`

Bounded in-memory LRU backed by an optional persistent store.

### `__init__(self, persistent: PersistentTranslationStore | None, metrics: TranslationMetrics, max_entries: int = 1000) -> None`

### `get(self, fingerprint: str, target_language: str) -> CachedTranslation | None`

### `put(self, fingerprint: str, target_language: str, value: CachedTranslation, profile: TranslationProfile) -> None`

### `is_negative(self, fingerprint: str, target_language: str) -> bool`

### `put_negative(self, fingerprint: str, target_language: str, profile: TranslationProfile) -> None`

### `clear_memory(self) -> None`

Release this session's bounded LRU without mutating shared storage.

**Internal methods**

### `_put_memory(self, key: str, value: CachedTranslation) -> None`

## Functions

### `get_default_translation_store() -> RedisTranslationStore`

Return the process-scoped lazy Redis adapter shared by all sessions.

### `viewed_cache_fingerprint(text_fingerprint: str, source_language: str, target_language: str, mode: str, policy_version: str) -> str`

Partition both LRU and Redis without changing legacy key construction.

## Internal functions

### `_record_write_skipped(exc: RedisError) -> None`

### `_create_redis_client() -> Any`

### `_translation_key(fingerprint: str, target_language: str) -> str`

### `_negative_key(fingerprint: str, target_language: str) -> str`

### `_memory_key(fingerprint: str, target_language: str) -> str`
