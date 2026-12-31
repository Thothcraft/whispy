# `utils.pusher`

<small>`utils/pusher.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher.py)</small>

**`_CIRCUIT_STATE_MAP`** = `{'closed': 0, 'open': 1, 'half_open': 2}`


## class `CircuitState(str, Enum)`

- **`CLOSED`** = `'closed'`
- **`OPEN`** = `'open'`
- **`HALF_OPEN`** = `'half_open'`

## class `PusherCircuitBreakerOpen(Exception)`

Raised when the circuit breaker is open and rejecting connections.

## class `PusherCircuitBreaker`

Pod-level circuit breaker for pusher connections.

Tracks failures across all sessions on this process. When failure rate
exceeds the threshold, the breaker trips OPEN and all connect attempts
fail-fast until a cooldown period passes. A single probe is allowed in
HALF_OPEN state; if it succeeds the breaker closes, if it fails the
breaker reopens.

Thread-safety: asyncio is single-threaded per event loop, so no locks
are needed for state reads/writes. The probe lock ensures only one
coroutine attempts the HALF_OPEN probe at a time.

### `__init__(self, failure_threshold: int = 20, failure_window: float = 30.0, cooldown: float = 60.0)`

### `state(self) -> CircuitState`

`@property`

### `record_failure(self)`

### `record_success(self, *, is_probe: bool = False)`

### `can_attempt(self) -> bool`

Check if a connection attempt is allowed.

### `acquire_probe(self) -> bool`

Try to become the single HALF_OPEN probe. Returns True if acquired.

**Internal methods**

### `_update_metric(self)`

## Functions

### `get_circuit_breaker() -> PusherCircuitBreaker`

### `async connect_to_trigger_pusher(uid: str, sample_rate: int = 8000, retries: int = 3, is_active: Optional[Callable[..., Any]] = None, client_kind: str = 'unknown', audio_timeline: Optional[int] = None, record_close_protocol: Optional[int] = None)`

## Internal functions

### `async _connect_to_trigger_pusher(uid: str, sample_rate: int = 8000, client_kind: str = 'unknown', audio_timeline: Optional[int] = None, record_close_protocol: Optional[int] = None)`
