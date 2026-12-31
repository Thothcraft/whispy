# `whispy.whispy.models.registry`

<small>`whispy/whispy/models/registry.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/models/registry.py)</small>

Model plugin registry — ``whispy.model("name")`` → ModelHandle.

Model plugins are ``Processor`` implementations registered under the
``whispy.models`` entry-point group::

    [project.entry-points."whispy.models"]
    opencv-haar-person = "whispy_model_opencv_person:HaarPersonModel"

The built-in processors (``rule``, ``torchscript``, ``fusion``) are
registered through the same mechanism so ``whispy.models()`` lists
everything uniformly.

## class `ModelHandle`

An installed model: metadata + ``bind()``/``predict()``.

``bind`` maps the model's named inputs to SensorHandles and returns
a :class:`ModelRunner` that owns its own streams and window builder.

### `__init__(self, name: str, processor: Processor, config: Optional[Dict[str, Any]] = None)`

### `metadata(self)`

### `inputs(self) -> List[ModelInput]`

`@property`

Declared model inputs (capability form when available).

### `health(self) -> Dict[str, Any]`

### `bind(self, *args: SensorHandle, window_seconds: Optional[float] = None, device_id: str = '', **inputs: SensorHandle) -> ModelRunner`

Bind named inputs to sensor handles.

``model.bind(video=camera)`` binds input ``video`` to ``camera``.
With a single declared input, ``model.bind(camera)`` works too.

### `predict(self, window: SensorWindow) -> Prediction`

Run the model on an externally-built window/capture.

## Functions

### `installed_models() -> Dict[str, Type[Processor]]`

All loadable model classes: built-ins + ``whispy.models`` plugins.

### `models() -> List[Dict[str, Any]]`

Inventory of installed model plugins (built-ins + entry points).

### `model(name: str, config: Optional[Dict[str, Any]] = None, artifact: Optional[bytes] = None, **config_kw: Any) -> ModelHandle`

Instantiate an installed model plugin by name.

``whispy.model("opencv-haar-person")`` or, for built-ins,
``whispy.model("rule", config={...})``. Keyword args merge into
``config``.

## Internal functions

### `_builtin_models() -> Dict[str, Type[Processor]]`
