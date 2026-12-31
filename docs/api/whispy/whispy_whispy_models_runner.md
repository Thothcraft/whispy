# `whispy.whispy.models.runner`

<small>`whispy/whispy/models/runner.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/models/runner.py)</small>

ModelRunner — binds a model's named inputs to concrete SensorHandles.

Each active model gets its own runner with its own stream subscriptions
and window builder — no global synchronizer decides all model inputs::

    RuntimeModel / ModelHandle
        └── ModelRunner
               ├── input bindings   {"audio": SensorHandle(rpi1/mic)}
               ├── stream subscriptions (local, LAN, fixture — all equal)
               ├── window builder   (WindowSynchronizer per runner)
               ├── processor/model
               └── predictions

The runner does not care where a handle comes from: a LAN handle and a
local handle both produce ``SensorSample`` streams.

**`BINDINGS_KEY`** = `'_bindings'`


## class `ModelRunner`

Runs one model against its own bound sensor streams.

Parameters
----------
processor:
    The model implementation (``Processor`` interface).
bindings:
    ``input_name → SensorHandle``. Handles may be local, LAN, or
    fixture — the runner treats them identically.
window_seconds:
    Default rolling window length for :meth:`predict`.
device_id:
    Execution node id stamped onto predictions.

- **`close`** = `stop`

### `__init__(self, processor: Processor, bindings: Mapping[str, SensorHandle], inputs: Optional[List[ModelInput]] = None, window_seconds: float = 2.0, device_id: str = '', stale_after_s: float = 5.0, manifest: Optional[ModelManifest] = None, runtime_id: str = '', execution_class: str = 'local')`

### `start(self) -> 'ModelRunner'`

Open a SampleStream per binding and start ingestion.

### `stop(self) -> None`

### `__enter__(self) -> 'ModelRunner'`

### `__exit__(self, *exc) -> None`

### `predict(self, window_seconds: Optional[float] = None, warmup_s: Optional[float] = None) -> Prediction`

Cut one window over the bound streams and run the model.

``warmup_s`` defaults to the window length so first-time callers
get a populated window; pass 0 to predict on whatever is buffered.

### `predict_window(self, window: SensorWindow) -> Prediction`

Run the model on an externally-built window (e.g. a capture).

### `stream_predictions(self, interval_s: Optional[float] = None) -> Iterator[Prediction]`

Yield predictions continuously at ``interval_s`` cadence.

### `infer(self, request: Optional[InferenceRequest] = None, window_seconds: Optional[float] = None, warmup_s: Optional[float] = None) -> InferenceResult`

Run one inference and return a canonical InferenceResult.

Wraps :meth:`predict` with a complete :class:`InferenceTrace`:
model identity, artifact hash, runtime id, execution device/class,
input bindings, input interval, latency and confidence.

**Internal methods**

### `_window(self, window_seconds: Optional[float] = None) -> SensorWindow`

### `_trace(self, request: InferenceRequest, started: float, latency_ms: Optional[float], confidence: Optional[float], interval: Optional[Dict[str, float]] = None) -> InferenceTrace`

## Functions

### `bound_sensor_id(window: SensorWindow, input_name: str) -> Optional[str]`

Resolve a model input name to the bound sensor id in a window.

### `bound_samples(window: SensorWindow, input_name: str)`

Samples for a named model input (empty list when absent).

### `bindings_from_config(inputs: List[ModelInput], binding_cfgs: List[Dict[str, Any]], local_device = None, lan_resolver = None) -> Dict[str, 'SensorHandle']`

Resolve ``ModelBinding`` configs to SensorHandles.

``local_device`` is a DeviceHandle for ``source="local"`` bindings;
``lan_resolver`` is ``callable(host, config) → DeviceHandle`` for
``source="lan"`` (defaults to ``whispy.lan``).
