# `utils.observability.sync_phases`

<small>`utils/observability/sync_phases.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/sync_phases.py)</small>

Aggregate sync-attempt timing; context follows the existing executor dispatch.

**`PHASES`** = `('decode_vad', 'gcs', 'parakeet', 'speaker_id', 'firestore')`

**`DURATION`** = `Histogram('omi_sync_phase_duration_seconds', 'Sync phase operation latency including failures; overlapping operations ar`

**`CALLS`** = `Histogram('omi_sync_phase_calls_per_job', 'Phase operation calls per sync pipeline attempt including zero calls and retr`

**`P`** = `ParamSpec('P')`

**`R`** = `TypeVar('R')`


## class `_Attempt` *(internal)*

### `__init__(self, lane: str)`

### `record(self, phase: str, elapsed: float) -> None`

### `finish(self) -> None`

## class `_BackgroundFlush` *(internal)*

One worker and one pending signal, regardless of request volume.

### `__init__(self) -> None`

### `enqueue(self) -> None`

### `stop(self) -> None`

Close admission; the worker's timed queue wait also wakes it when idle.

**Internal methods**

### `_run(self) -> None`

## Functions

### `sync_phase(phase: str) -> Callable[[Callable[P, R]], Callable[P, R]]`

Time a leaf operation only within a sync attempt; never inspect its data.

### `sync_attempt(fn: Callable[P, Awaitable[R]]) -> Callable[P, Awaitable[R]]`

Emit calls once on success, failure or cancellation, then reset context.

### `async shutdown_sync_metrics(timeout: float = 2.0) -> bool`

Stop/drain the exporter, waiting at most two seconds without blocking the loop.

An exporter still stuck at the deadline remains daemonized; it exits after
draining when the export returns, but cannot hold process shutdown open.

### `export_snapshot() -> None`

Best-effort cumulative distributions, at most once/five minutes per instance.

Runtime ADC needs monitoring.timeSeries.create. Only fixed metric labels and
platform process identity leave the instance. Failed writes are retried on
the next request; no provider payloads, exceptions or credentials are logged.

### `observe_sync_call(phase: str, fn: Callable[P, R], *args: P.args, **kwargs: P.kwargs) -> R`

Instrument the actual outbound operation, including each retry/fallback.

### `sync_phase_timer(phase: str) -> Iterator[None]`

`@contextmanager`

### `current_sync_lane() -> str | None`

The lane of the sync attempt in this context, or None outside one.

### `set_sync_metrics_lane(lane: str) -> None`

## Internal functions

### `_enqueue_export() -> None`

No network/ADC, waits, or export exceptions on the request path.

### `_distribution(metric: Histogram, lane: str, phase: str) -> dict[str, Any] | None`
