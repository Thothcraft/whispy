# `utils.stt.safe_socket`

<small>`utils/stt/safe_socket.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/safe_socket.py)</small>

SafeDeepgramSocket — connection wrapper with auto-keepalive and dead detection (#5870).

This module is intentionally lightweight (no heavy imports) so that unit tests
can import SafeDeepgramSocket without pulling in GCP/storage dependencies.

Architecture: SafeDeepgramSocket is the SOLE keepalive owner for a DG connection.
No other layer (GatedSTTSocket, transcribe.py) should call keep_alive() directly.
A background daemon thread sends keepalive when idle > keepalive_interval_sec.

## class `KeepaliveConfig`

Configuration for auto-keepalive behavior.

keepalive_interval_sec: send keepalive after this much idle time (must be > 0).
check_period_sec: how often the background thread checks for idle (must be > 0).

DG idle timeout is 10s. Default 5s interval with 1s check gives ample margin.

Decorators: `dataclass(frozen=True)`

- **`keepalive_interval_sec`** = `float`
- **`check_period_sec`** = `float`

### `__post_init__(self)`

## class `SafeDeepgramSocket(STTSocket)`

Wraps a raw Deepgram LiveConnection with auto-keepalive and dead-connection detection.

Auto-keepalive: A background daemon thread sends keepalive when the connection
has been idle (no send/finalize) for longer than keepalive_interval_sec.
Thread starts eagerly in constructor — the main DG socket can be idle from
creation (e.g. during speech profile phase) and needs protection immediately.

Dead detection: Monitors send(), keep_alive(), and finalize() failures. When
any provider operation returns False or raises, it marks the connection as
permanently dead (one-way latch).

This is the SOLE keepalive owner — GatedSTTSocket and orchestrator code
must NOT call keep_alive() directly.

- **`replay_limits`** = `ReplayLimits()`

### `__init__(self, dg_connection: Any, cfg: Optional[KeepaliveConfig] = None, clock: Callable[[], float] = time.monotonic)`

### `is_connection_dead(self) -> bool`

`@property`

True if DG connection has been detected as dead.

### `death_reason(self) -> Optional[str]`

`@property`

Why the connection died, or None if still alive.

### `keepalive_count(self) -> int`

`@property`

Number of keepalives successfully sent by the background thread.

### `send(self, data: bytes) -> bool`

Send audio to DG and report whether the provider accepted it.

### `set_close_reason(self, reason: str) -> None`

Record a close reason from external source (e.g., DG on_close/on_error callback).

Close and error callbacks are terminal provider events: latch the socket
dead before any subsequent audio send can be accepted. Only stores the
first reason — subsequent calls are no-ops since the first close event
is the root cause.

### `finalize(self) -> None`

Flush pending transcript.

### `finish(self) -> None`

Stop keepalive thread and close DG connection. Idempotent.

**Internal methods**

### `_keepalive_loop(self)`

Background loop: send keepalive when idle > interval.

### `_send_keepalive_locked(self)`

Send keepalive to DG. Caller MUST hold self._lock.
