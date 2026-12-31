# `utils.external_polling_cache`

<small>`utils/external_polling_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_polling_cache.py)</small>

Opt-in developer polling policy; no plaintext identity leaves the process.

**`NORMAL_TTL`** = `10`

**`NEGATIVE_TTL`** = `10`

**`CADENCE_SCRIPT`** = `"\nlocal clock = redis.call('TIME')\nlocal now = tonumber(clock[1]) + tonumber(clock[2]) / 1000000\nlocal old = redis.ca`


## class `NegativeEntry`

Decorators: `dataclass(frozen=True)`

- **`key`** = `str`
- **`expires_at`** = `float`

## Functions

### `identity(request: Any, uid: str, context: Any) -> str`

### `rollout_percent() -> int`

### `enabled(digest: str) -> bool`

### `adaptive_ttl(client: Any, request: Any, uid: str, context: Any, query: dict | None = None) -> int`

### `negative_key(request: Any, uid: str, context: Any, item_id: str) -> NegativeEntry | None`

### `missing(client: Any, entry: NegativeEntry | None) -> bool`

### `remember_missing(client: Any, entry: NegativeEntry | None) -> None`
