# `utils.listen_reconnect_budget`

<small>`utils/listen_reconnect_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/listen_reconnect_budget.py)</small>

Bounded process-local admission for rapid listen reconnects.

## class `_Bucket` *(internal)*

Decorators: `dataclass`

- **`tokens`** = `float`
- **`updated_at`** = `float`

## class `ListenReconnectBudget`

Token bucket keyed by uid with LRU and idle TTL bounds.

### `__init__(self, *, per_minute: float = 6, burst: float = 3, max_entries: int = 20000, ttl_seconds: float = 900, clock: Callable[[], float] = time.monotonic) -> None`

### `admit(self, uid: str, device_id: str | None = None) -> tuple[bool, int]`

Consume one token and return (admitted, retry_after_seconds).

### `size(self) -> int`

`@property`

## Internal functions

### `_configured_budget() -> ListenReconnectBudget`
