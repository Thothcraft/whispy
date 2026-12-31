# `whispy.whispy.sensors.base`

<small>`whispy/whispy/sensors/base.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/sensors/base.py)</small>

Whispy sensor driver/adapter contracts.

A driver produces real :class:`~whispy.contracts.SensorSample` streams —
never availability booleans. Health is reported separately via
:meth:`SensorDriver.health` and ``Sensor.online``.

Two plugin interfaces live here:

- **SensorDriver** (legacy) — one driver ↔ one sensor:
  ``discover()`` → ``open(config)`` → ``stream()`` → ``close()``.
- **SensorAdapter** (current) — one adapter ↔ zero or more physical
  sensors: ``discover()`` → ``list[SensorDescriptor]`` then
  ``connect(descriptor, config)`` → ``SensorHandle``.

:class:`SensorDriverAdapter` wraps any legacy driver into the adapter
interface so existing drivers keep working during the migration.

Third-party plugins register under the ``whispy.sensors`` entry-point
group::

    [project.entry-points."whispy.sensors"]
    realsense = "whispy_sensor_realsense:RealSenseAdapter"

**`ENTRY_POINT_GROUP`** = `'whispy.sensors'`


## class `SensorMeta`

Driver metadata — powers registry listings and config UIs.

Decorators: `dataclass`

- **`name`** = `str`
- **`version`** = `str`
- **`modalities`** = `tuple`
- **`description`** = `str`
- **`config_schema`** = `Dict[str, Any]`
- **`maintainer`** = `Optional[str]`

## class `HealthReport`

Decorators: `dataclass`

- **`status`** = `str`
- **`detail`** = `str`
- **`metrics`** = `Dict[str, Any]`

## class `SensorDriver(ABC)`

Base class for Whispy sensor drivers.

Lifecycle: ``discover()`` → ``open(config)`` → ``stream()`` →
``close()``. ``health()`` may be polled any time after ``open``.

### `metadata(self) -> SensorMeta`

`@abstractmethod`

Static driver metadata.

### `discover(self) -> List[Dict[str, Any]]`

`@abstractmethod`

Return attached devices this driver can handle (may be empty).

### `open(self, config: Optional[Dict[str, Any]] = None) -> None`

`@abstractmethod`

Acquire the hardware; ``config`` validated against config_schema.

### `stream(self) -> Iterator[SensorSample]`

`@abstractmethod`

Yield real measurement samples until ``close()``; interruptible.

### `close(self) -> None`

`@abstractmethod`

Release the hardware; safe to call twice.

### `health(self) -> HealthReport`

### `calibrate(self) -> Dict[str, Any]`

Optional driver-specific calibration; default unsupported.

## class `SensorAdapter(ABC)`

New-style source adapter — discovers observation-source instances.

Lifecycle::

    adapter.discover()          → list[SourceDescriptor] (0..n)
    adapter.connect(desc, cfg)  → SourceHandle (opened lazily)
    adapter.close()             → release adapter-level resources

Unlike :class:`SensorDriver`, an adapter is *not* bound to a single
source: a camera adapter discovers every attached camera, a Sense
HAT adapter exposes imu/temperature/humidity/pressure descriptors.

``source_class`` is ``"sensor"`` for physical hardware. Context
sources (battery, foreground app, calendar…) subclass
:class:`ContextAdapter` instead — they are never fake sensors.

- **`source_class`** = `str`

### `metadata(self) -> SensorMeta`

`@abstractmethod`

Static adapter metadata.

### `discover(self) -> List[SensorDescriptor]`

`@abstractmethod`

Enumerate physical sensors this adapter can serve (may be []).

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

`@abstractmethod`

Open one discovered sensor; returns a SensorHandle.

### `health(self) -> HealthReport`

### `close(self) -> None`

Release adapter-level resources; safe to call twice.

## class `ContextAdapter(SensorAdapter)`

Adapter for non-physical observation sources (§4).

Context sources produce :class:`~whispy.contracts.Observation`-shaped
data (battery state, foreground application, location fixes, calendar
entries) whose descriptors carry ``source_class="context"``.

- **`source_class`** = `str`

**Internal methods**

### `_mark_context(descriptors: List[SensorDescriptor]) -> List[SensorDescriptor]`

`@staticmethod`

Tag discovered descriptors as context sources.

## class `_DriverSensorHandle` *(internal)*

SensorHandle over a legacy driver's open()/stream() pair.

Defined here (not devices.base) to avoid an import cycle; satisfies
the SensorHandle interface structurally.

### `__init__(self, driver: 'SensorDriver', descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `info(self)`

`@property`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

### `latest(self) -> Optional[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_ensure_open(self) -> None`

## class `SensorDriverAdapter(SensorAdapter)`

Wraps a legacy :class:`SensorDriver` into the adapter interface.

``discover()`` maps the driver's ``discover()`` dicts × advertised
modalities to :class:`SensorDescriptor` objects. When a discovered
device reports a ``hardware_id`` the descriptor id is stable
(``<modality>-<hash>``); otherwise it falls back to the historical
``<modality>-<index>`` form so existing inventory ids are preserved.

### `__init__(self, driver: Union[SensorDriver, Type[SensorDriver]], name: str = '')`

### `driver(self) -> SensorDriver`

`@property`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[SensorDescriptor]`

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None) -> _DriverSensorHandle`

### `health(self) -> HealthReport`

### `close(self) -> None`

**Internal methods**

### `_safe_meta(self) -> SensorMeta`

## Functions

### `installed_drivers() -> Dict[str, Type[SensorDriver]]`

Discover legacy drivers registered under the entry-point group.

### `builtin_drivers() -> Dict[str, Type[SensorDriver]]`

Drivers shipped inside whispy itself and auto-detected on ``local()``.

``FixtureDriver`` is intentionally excluded — recorded fixtures are
instantiated explicitly in tests, never auto-discovered as hardware.

### `all_drivers() -> Dict[str, Type[SensorDriver]]`

Built-in drivers merged with entry-point drivers (entry points win).

### `installed_adapters() -> Dict[str, SensorAdapter]`

Instantiate every sensor plugin as a :class:`SensorAdapter`.

Entry points that export a legacy ``SensorDriver`` are wrapped in
:class:`SensorDriverAdapter`; plugins that fail to load are skipped
(their error is visible via ``PluginRegistry.discover_sensors()``).

### `all_adapters() -> Dict[str, SensorAdapter]`

Built-in drivers (wrapped) merged with entry-point adapters.

### `check_driver(driver: SensorDriver, max_samples: int = 5, timeout_s: float = 10.0) -> Dict[str, Any]`

Conformance check: discover → open → stream → health → close.

Returns a report dict; ``report["passed"]`` is True when the driver
satisfies the contract (valid samples, monotonic timestamps, clean
shutdown).
