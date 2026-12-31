# `whispy.whispy.actuators.base`

<small>`whispy/whispy/actuators/base.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/actuators/base.py)</small>

Actuator contract — real execution outcomes only (§7.6, §17).

Every actuator returns an :class:`~whispy.contracts.ActionResult` whose
status is one of ``queued | executing | succeeded | failed |
unsupported``. No actuator may report ``succeeded`` merely because its
configuration parsed — success requires a confirmed downstream effect or
a provider acknowledgement.

**`ENTRY_POINT_GROUP`** = `'whispy.actuators'`

**`_ALIASES`** = `{'ha': 'home_assistant', 'device_action': 'device', 'gpio': 'device', 'local': 'device', 'remote': 'lan', 'node': 'lan'}`


## class `Actuator(ABC)`

Base class for all actuator plugins.

- **`actuator_type`** = `str`

### `__init__(self, config: Optional[Dict[str, Any]] = None)`

### `execute(self, action: Action, prediction: Prediction) -> ActionResult`

`@abstractmethod`

Perform the action; return the confirmed outcome.

### `supported(self) -> bool`

Whether this actuator can run in the current environment.

### `trigger(self, action: Action, prediction: Prediction) -> ActionResult`

Gate + execute an action for a prediction.

Applies confidence gating and label filtering before dispatch;
the returned result is always explicit.

### `to_dict(self) -> Dict[str, Any]`

## class `ActuatorMeta`

Adapter metadata — powers registry listings and config UIs.

Decorators: `dataclass`

- **`name`** = `str`
- **`version`** = `str`
- **`kinds`** = `tuple`
- **`description`** = `str`
- **`config_schema`** = `Dict[str, Any]`
- **`maintainer`** = `Optional[str]`

## class `ActuatorHandle(ABC)`

A controllable actuator on a device (local or remote).

``execute`` takes an :class:`ActuatorCommand` — an operation name
plus params — and returns an explicit :class:`ActionResult`.

### `info(self) -> ActuatorDescriptor`

`@property` `@abstractmethod`

Static actuator descriptor.

### `execute(self, command: ActuatorCommand) -> ActionResult`

`@abstractmethod`

Perform ``command``; return the confirmed outcome.

### `supports(self, operation: str) -> bool`

### `close(self) -> None`

Release the actuator; safe to call twice.

## class `ActuatorAdapter(ABC)`

Discovers physical actuators and connects handles to them.

Mirrors :class:`~whispy.sensors.base.SensorAdapter`::

    adapter.discover()         → list[ActuatorDescriptor] (0..n)
    adapter.connect(desc, cfg) → ActuatorHandle

### `metadata(self) -> ActuatorMeta`

`@abstractmethod`

Static adapter metadata.

### `discover(self) -> List[ActuatorDescriptor]`

`@abstractmethod`

Enumerate physical actuators this adapter can serve.

### `connect(self, descriptor: ActuatorDescriptor, config: Optional[Dict[str, Any]] = None) -> ActuatorHandle`

`@abstractmethod`

Open one discovered actuator; returns an ActuatorHandle.

### `health(self) -> Dict[str, Any]`

### `close(self) -> None`

Release adapter-level resources; safe to call twice.

## Functions

### `actuator_executors() -> Dict[str, Type[Actuator]]`

`@functools.lru_cache(maxsize=1)`

Action-executor plugins: built-ins + ``whispy.actuators`` entries.

Entry points exporting an :class:`Actuator` subclass register under
their ``actuator_type``; ``ActuatorAdapter`` subclasses in the same
group are device adapters, not executors, and are skipped here.
The scan is cached — entry points are fixed once the process starts.

### `installed_actuator_adapters() -> Dict[str, ActuatorAdapter]`

Instantiate every ``whispy.actuators`` adapter plugin.

### `create_actuator(action: Action) -> Actuator`

Instantiate the action-executor plugin for an Action contract.

## Internal functions

### `_builtin_executors() -> Dict[str, Type[Actuator]]`
