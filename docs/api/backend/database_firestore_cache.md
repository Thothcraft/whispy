# `database.firestore_cache`

<small>`database/firestore_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/firestore_cache.py)</small>

Conservative Redis read-through cache for Firestore projections.

The cache is intentionally projection-oriented. Do not use it to cache whole
``users/{uid}`` documents: user docs mix low-risk preferences with entitlement,
BYOK, privacy consent, and data-protection fields that require stricter
correctness guarantees.

**`_GLOBAL_VERSION`** = `os.getenv('FIRESTORE_CACHE_GLOBAL_VERSION', '1')`


## class `CachePolicy`

Policy for one typed Firestore cache namespace.

Decorators: `dataclass(frozen=True)`

- **`namespace`** = `str`
- **`version`** = `int`
- **`ttl_seconds`** = `int`
- **`jitter_ratio`** = `float`
- **`enabled_env_var`** = `str`
- **`max_payload_bytes`** = `int`

## Functions

### `is_enabled(policy: CachePolicy) -> bool`

Return whether cache reads/writes are enabled for this policy.

Global flag defaults to false. A per-namespace override can also enable or
disable a single policy, e.g. FIRESTORE_CACHE_USER_LANGUAGE_ENABLED=true.

### `make_cache_key(policy: CachePolicy, entity_id: str) -> str`

Build a deterministic, versioned key for a typed projection.

Entity IDs are base64url encoded instead of sanitized with string
replacement so cache keys are collision-free. For example, ``a:b`` and
``a_b`` must not map to the same Redis key because this cache can hold
per-user projections.

### `invalidate(policy: CachePolicy, entity_id: str) -> None`

Best-effort invalidation. Redis failures are logged and swallowed.

### `get_or_fetch(policy: CachePolicy, entity_id: str, fetch_fn: Callable[[], Any]) -> Any`

Return cached projection or call ``fetch_fn`` and populate Redis.

Correctness source remains Firestore. If cache is disabled, Redis is down,
the cached value is malformed/stale, or serialization fails, this function
falls back to ``fetch_fn`` and returns its result.

## Internal functions

### `_fetch(policy: CachePolicy, fetch_fn: Callable[[], Any]) -> Any`

### `_ttl_with_jitter(policy: CachePolicy) -> int`

### `_set(policy: CachePolicy, key: str, payload: Any, now: Optional[float] = None) -> None`

### `_json_default(value: Any) -> Any`

### `_json_object_hook(value: dict[str, Any]) -> Any`
