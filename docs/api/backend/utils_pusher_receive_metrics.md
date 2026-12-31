# `utils.pusher_receive_metrics`

<small>`utils/pusher_receive_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_receive_metrics.py)</small>

Closed-label socket observations; timers never interrupt the observed work.

**`STAGES`** = `('record_begin', 'custody_commit', 'projection_enqueue', 'inline_finish', 'drain', 'drain_readback', 'drain_upload', 'dr`

**`AGE_BUCKETS`** = `('<5m', '5m_to_30m', '30m_plus')`

**`FRAME_KINDS`** = `('heartbeat', 'audio', 'control', 'invalid')`

**`CLOSE_REASONS`** = `('peer', 'receive_timeout', 'queue_wait_timeout', 'application_error', 'cancelled', 'protocol_error', 'rejected')`

**`FRAMES_SEEN`** = `('none', 'control_only', 'audio')`

**`WORK_STALL_SECONDS`** = `300.0`

**`WORK_BUCKETS`** = `(0.5, 1, 5, 30, 60, 300, 600, 3600)`

**`SOCKET_FRAMES`** = `Counter('pusher_socket_frames_total', 'Frames actually received by socket age', ['kind', 'age_bucket'])`

**`WORK_STALLS`** = `Counter('pusher_receive_work_stalls_total', 'Receive work waits crossing 300 seconds', ['stage'])`

**`WORK_STALLED`** = `Gauge('pusher_receive_work_stalled_handlers', 'Current receive work waits beyond 300 seconds', ['stage'])`

**`WORK_DURATION`** = `Histogram('pusher_receive_work_duration_seconds', 'Receive work duration on completion or cancellation', ['stage'], buck`

**`SOCKET_CLOSED`** = `Counter('pusher_socket_closed_total', 'Handler exits, including drain, by socket age and received frame class', ['reason`


## class `SocketObservation`

### `__init__(self) -> None`

### `frame(self, header: int | None) -> None`

### `close(self) -> None`

## Functions

### `age_bucket(seconds: float) -> str`

### `observe_work(stage: Stage) -> Iterator[None]`

`@contextmanager`

One crossing per wait, with synchronous unwind even during cancellation.
