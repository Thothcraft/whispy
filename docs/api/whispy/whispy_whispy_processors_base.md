# `whispy.whispy.processors.base`

<small>`whispy/whispy/processors/base.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/processors/base.py)</small>

Processor contract — consumes real SensorWindows, emits Predictions.

## class `ProcessorMeta`

Registry/discovery metadata for a processor.

Decorators: `dataclass`

- **`name`** = `str`
- **`version`** = `str`
- **`processor_type`** = `str`
- **`sensor`** = `str`
- **`task`** = `str`
- **`inputs`** = `tuple`
- **`outputs`** = `tuple`
- **`hardware_reqs`** = `Dict[str, Any]`
- **`config_schema`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

## class `Processor(ABC)`

Base class for all deployable processors.

### `metadata(self) -> ProcessorMeta`

`@abstractmethod`

Registry metadata: name, type, inputs, outputs, config schema.

### `predict(self, window: SensorWindow) -> Prediction`

`@abstractmethod`

Map a sensor window to a prediction.

### `configure(self, config: Dict[str, Any]) -> None`

Apply per-device tunables. Default no-op.

### `health(self) -> Dict[str, Any]`

## Functions

### `create_processor(manifest_or_config: Dict[str, Any], artifact: Optional[bytes] = None) -> Processor`

Instantiate the processor named by a manifest/config.

``processor`` selects the implementation: ``rule`` → RuleProcessor,
``torchscript`` → TorchScriptProcessor, ``fusion`` → FusionProcessor.
