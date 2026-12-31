# `utils.stt.resilient_stream`

<small>`utils/stt/resilient_stream.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/resilient_stream.py)</small>

Session-local, bounded PCM replay for a replaced live provider socket.

**`RING_SECONDS`** = `15`

**`RECOVERY_CAPTURE_SECONDS`** = `150`

**`WINDOW_SILENCE_TAIL_SECONDS`** = `15`


## class `ResilientAudio`

### `__init__(self, sample_rate: int, *, ring_seconds: int = RING_SECONDS, strict_replay: bool = False, recovery_enabled: bool | None = None) -> None`

### `buffered_bytes(self) -> int`

`@property`

### `capture_bounds(self) -> tuple[int, int]`

`@property`

Retained capture interval; an empty ring has equal boundaries.

### `projected_span_samples(self, data: bytes, start_sample: int | None) -> int`

Capture-time span after a send, including VAD-gated gaps.

### `would_overflow(self, data: bytes, start_sample: int | None) -> bool`

### `append(self, data: bytes, start_sample: int | None) -> None`

### `append_bounded(self, data: bytes, start_sample: int | None, *, max_entries: int = 8192) -> int`

Append under the byte/entry caps; returns dropped PCM bytes to meter.

An oversized packet is sliced to its newest cap-sized suffix before it
lands; afterwards the oldest retained entries are evicted first. The
caller meters the returned bytes once — nothing is dropped silently.

### `finalize_through(self, sample: int) -> int`

### `snapshot(self) -> tuple[tuple[int, bytes], ...]`

### `record_replay(self, provider: str, samples: int) -> None`

### `close(self) -> None`

### `reserve_replacement_headroom(self) -> None`

**Internal methods**

### `_trim(self) -> None`

## class `ReplayFilterMixin`

- **`host`** = `Any`

**Internal methods**

### `_window_ring(self) -> ResilientAudio | None`

### `_filter_replayed_segments(self, segments: list[dict[str, Any]], provider: str | None) -> list[dict[str, Any]]`

## Functions

### `trim_window_replay_to_anchor(ring: ResilientAudio | None, socket: Any) -> None`

Discard only capture samples before the window's emitted sentence anchor.

### `window_replay_action(ring: ResilientAudio | None, socket: Any, data: bytes, start_sample: int | None) -> Literal['append', 'trim', 'failover']`

Reserve replay space after reconciling emitted text with the capture ring.

### `socket_is_finishing(socket: Any, *, include_unmanaged_finishing: bool = False) -> bool`

Read the teardown latch through managed and legacy wrappers.

### `retire_window_replay_socket(receiver: Any, socket: Any) -> None`

### `async replay_chunks(socket: Any, chunks: tuple[tuple[int, bytes], ...], *, source: ResilientAudio | None, provider: str, is_active: Callable[[], bool] = lambda: True, pacer: ReplayPacer | None = None, deadline: float | None = None, await_writes: bool = False) -> int | None`

Return the first rejected sample, or None when the snapshot was accepted
and (with ``await_writes``) its frozen transport writes have completed.

``deadline`` is the absolute prefix wall on the module clock: the caller
passes ``min(began + prefix wall, episode deadline)`` so enqueues
AND the frozen-write wait share the 20s prefix budget — REPLAY_WALL then
measures real prefix delivery, not just admission.
