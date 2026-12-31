# `whispy.whispy.processors.torchscript`

<small>`whispy/whispy/processors/torchscript.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/processors/torchscript.py)</small>

TorchScriptProcessor — executes .pt artifacts on real windows.

## class `TorchScriptProcessor(Processor)`

Runs a TorchScript model against window tensors.

Config/manifest::

    {
        "processor": "torchscript",
        "name": "radar-occupancy-v2",
        "inputs": [{"sensor": "radar", "window_seconds": 2.0}],
        "outputs": ["empty", "occupied"]
    }

``artifact`` is the raw ``.pt`` bytes. The model receives one tensor
per declared input (samples flattened to float32) and must return a
score vector aligned with ``outputs``.

### `__init__(self, config: Dict[str, Any], artifact: Optional[bytes] = None, meta: Optional[ProcessorMeta] = None)`

### `metadata(self) -> ProcessorMeta`

### `load(self, artifact: bytes) -> None`

Load a TorchScript artifact; raises when torch is unavailable.

### `loaded(self) -> bool`

`@property`

### `predict(self, window: SensorWindow) -> Prediction`

**Internal methods**

### `_input_tensor(self, window: SensorWindow, sensor: str)`
