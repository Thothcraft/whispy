# `whispy.whispy.processors.fusion`

<small>`whispy/whispy/processors/fusion.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/processors/fusion.py)</small>

FusionProcessor — combines multiple modalities/processor outputs.

Fusion receives a SensorWindow whose ``modalities`` map carries explicit
missing/stale markers (§47). A fusion model must declare in its config
how to treat missing modalities::

    {
        "processor": "fusion",
        "name": "hvac-fusion",
        "inputs": [{"sensor": "radar"}, {"sensor": "env"}],
        "on_missing": "abstain"        # abstain | zero | ignore
    }

``abstain`` (default) returns an explicit low-confidence "unknown"
prediction when a required modality is missing or stale. ``zero`` is only
permitted when the manifest explicitly declares it — never silently.

**`_ON_MISSING`** = `('abstain', 'zero', 'ignore')`


## class `FusionProcessor(Processor)`

Fuses features across modalities, then applies a rule stage.

### `__init__(self, config: Dict[str, Any], meta: Optional[ProcessorMeta] = None)`

### `metadata(self) -> ProcessorMeta`

### `predict(self, window: SensorWindow) -> Prediction`

**Internal methods**

### `_resolve_sensor(window: SensorWindow, name: str) -> Optional[str]`

`@staticmethod`

### `_available(self, window: SensorWindow, resolved: Optional[str]) -> bool`

A required input is available only with live, non-empty data.
