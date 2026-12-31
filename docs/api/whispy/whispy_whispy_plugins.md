# `whispy.whispy.plugins`

<small>`whispy/whispy/plugins.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/plugins.py)</small>

Unified plugin registry — one discovery mechanism for all plugin kinds.

Whispy discovers third-party capabilities through three entry-point
groups::

    [project.entry-points."whispy.sensors"]
    opencv-camera = "whispy_sensor_opencv_camera:OpenCvCameraAdapter"

    [project.entry-points."whispy.models"]
    opencv-haar-person = "whispy_model_opencv_person:HaarPersonModel"

    [project.entry-points."whispy.actuators"]
    windows-speaker = "whispy_actuator_speaker:SpeakerAdapter"

Each group may contain either adapter-style classes (``discover()`` +
``connect()``) or legacy single-device classes (``SensorDriver`` /
action-executor ``Actuator``); the registry tags each entry with the
interface it satisfies so callers never have to guess.

Every plugin reports a uniform :class:`PluginInfo` — package name, entry
point name, version, availability, and any load error — so ``thoth
status`` and conformance tooling can render one consistent inventory.

**`SENSOR_GROUP`** = `'whispy.sensors'`

**`MODEL_GROUP`** = `'whispy.models'`

**`ACTUATOR_GROUP`** = `'whispy.actuators'`


## class `PluginInfo`

Registry record for one discovered plugin.

Decorators: `dataclass`

- **`name`** = `str`
- **`group`** = `str`
- **`package`** = `str`
- **`version`** = `str`
- **`kind`** = `str`
- **`cls`** = `Optional[Type]`
- **`available`** = `bool`
- **`error`** = `str`

### `to_dict(self) -> Dict[str, Any]`

## class `PluginRegistry`

Discovers and loads whispy plugins from entry points.

Results are cached per-process; call :meth:`refresh` after installing
new packages in the same interpreter.

### `__init__(self) -> None`

### `refresh(self) -> None`

### `discover_sensors(self) -> Dict[str, PluginInfo]`

Sensor plugins: ``adapter`` (new) or ``driver`` (legacy).

### `discover_models(self) -> Dict[str, PluginInfo]`

Model plugins: ``Processor`` implementations.

### `discover_actuators(self) -> Dict[str, PluginInfo]`

Actuator plugins: ``adapter`` (device handles) or ``executor``
(action executors like home_assistant/webhook).

### `all(self) -> Dict[str, PluginInfo]`

### `load(self, group: str, name: str) -> Type`

Load one plugin class or raise a descriptive error.

**Internal methods**

### `_scan(self, group: str) -> Dict[str, PluginInfo]`

## Functions

### `registry() -> PluginRegistry`

Shared process-wide registry.

## Internal functions

### `_classify(group: str, cls: Type) -> str`

Tag a loaded plugin class with the interface it satisfies.
