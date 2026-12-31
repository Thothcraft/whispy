# `utils.stt.soniox_capture_axis`

<small>`utils/stt/soniox_capture_axis.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/soniox_capture_axis.py)</small>

Bounded, measurement-only raw-socket evidence; never grants capture placement.

**`AXIS_DELTA`** = `Histogram('omi_soniox_capture_axis_delta_seconds', 'Raw original final-token/processing clocks minus socket-local refere`

**`AXIS_EVENTS`** = `Counter('omi_soniox_capture_axis_events_total', 'Successful raw Soniox wire frames and bounded diagnostic failures', ['e`

**`AXIS_COMPARISON`** = `Counter('omi_soniox_capture_axis_comparison_total', 'Joint raw final-token overshoot and compact ledger conservation per`

**`VALIDATION_DETAIL`** = `Counter('omi_audio_timeline_elapsed_validation_detail_total', 'Elapsed validation events separated by candidate/gate ava`


## class `_EnabledCollectors(Collector)` *(internal)*

Reserve names once, but expose neither metadata nor samples while OFF.

- **`metrics`** = `(AXIS_DELTA, AXIS_EVENTS, AXIS_COMPARISON, VALIDATION_DETAIL)`

### `describe(self) -> Iterable[Metric]`

### `collect(self) -> Iterable[Metric]`

## class `CaptureAxisDiagnostics`

Constant state per actual socket; offsets do not survive raw-socket replacement.

### `__init__(self, rate: int)`

### `bind(self, ledger: Callable[[], int | None], origin: int = 0, phase: str = 'initial') -> None`

### `sent(self, data: bytes | str) -> None`

Count actual binary frames, including unknown-provenance PCM.

Provider-internal finalize padding is not a wire byte and must never
inflate written PCM or acquire a synthetic capture origin.

### `response(self, msg: dict[str, Any]) -> None`

Observe before preseconds subtraction, idle offsets, VAD remap or leg rebase.

## Functions

### `enabled() -> bool`

### `diagnostic_error() -> None`

One static event label; telemetry failure must never affect transport.

### `disable_socket_diagnostics(socket: Any) -> None`

Setup callers stay outside the transport failure domain, even for wrappers.

### `validation_detail(provider: str, interval: Any, gate: Any, outcome: str) -> None`
