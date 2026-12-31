# `whispy.whispy.devices.local`

<small>`whispy/whispy/devices/local.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/devices/local.py)</small>

Local device — sensors/actuators on this machine or a LAN Thoth node.

Two modes:

- **In-process** (``whispy.local()`` with no host): enumerate adapters
  installed on this machine and stream directly from hardware.
- **LAN node** (``whispy.lan("rpi1.local", token=…)``): talk to a Thoth
  daemon's authenticated local API over HTTP.

Sensor inventory is descriptor-based: each adapter's ``discover()``
returns :class:`SensorDescriptor` objects representing *physical*
instances (``camera-f91a``), not modalities. ``sensor("camera")``
resolves only when exactly one camera is present.

## class `_LocalSensorHandle(SensorHandle)` *(internal)*

Lazily connects an adapter to one descriptor on first stream.

### `__init__(self, adapter: SensorAdapter, descriptor: SensorDescriptor, device_id: str, config: Optional[Dict[str, Any]] = None)`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `info(self) -> Sensor`

`@property`

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_connect(self)`

## class `_LocalActuatorHandle` *(internal)*

Lazily connects an actuator adapter to one descriptor.

### `__init__(self, adapter, descriptor: ActuatorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `descriptor(self) -> ActuatorDescriptor`

`@property`

### `info(self) -> ActuatorDescriptor`

`@property`

### `execute(self, command) -> ActionResult`

### `supports(self, operation: str) -> bool`

### `close(self) -> None`

**Internal methods**

### `_connect(self)`

## class `LocalDevice(DeviceHandle)`

Sensors/actuators on this machine via installed Whispy plugins.

``drivers`` accepts legacy ``SensorDriver`` instances/classes (wrapped
in :class:`SensorDriverAdapter`); ``adapters`` accepts
``SensorAdapter`` instances; ``actuator_adapters`` accepts
``ActuatorAdapter`` instances. When all are omitted, installed
plugins are auto-detected.

### `__init__(self, device_id: Optional[str] = None, drivers: Optional[Dict[str, Any]] = None, adapters: Optional[Dict[str, SensorAdapter]] = None, actuator_adapters: Optional[Dict[str, Any]] = None)`

### `open(self, configs: Optional[Dict[str, Dict[str, Any]]] = None) -> 'LocalDevice'`

Store per-adapter configs; hardware opens lazily on connect.

### `close(self) -> None`

### `info(self) -> Device`

`@property`

### `sensor_descriptors(self) -> List[SensorDescriptor]`

Physical sensor inventory — cached.

``discover()`` probes real hardware; on some drivers (DirectShow)
probing a capture index steals or blacks out a graph another handle
is streaming from. The daemon calls this per heartbeat, so the
result is cached and only recomputed on ``refresh()`` or when
``sensor()`` can't resolve an id.

### `refresh(self) -> 'LocalDevice'`

Drop cached descriptors; next call re-probes hardware.

### `sensors(self) -> List[Sensor]`

### `sensor(self, sensor_id_or_type: str) -> SensorHandle`

Resolve by descriptor id, name, adapter name, or modality.

A modality (``"camera"``) resolves only when exactly one sensor
matches — otherwise the error lists the candidate ids so the
caller can pick a stable id.

### `location(self) -> Dict[str, Any]`

This machine's self-resolved public geo (postal code, city).

### `actuators(self) -> List[ActuatorDescriptor]`

Actuator inventory — cached like sensor_descriptors().

### `actuator(self, actuator_id_or_kind: str) -> _LocalActuatorHandle`

**Internal methods**

### `_stable_id() -> str`

`@staticmethod`

### `_autodetect(self) -> None`

### `_autodetect_actuators(self) -> None`

### `_discover_sensors(self) -> List[SensorDescriptor]`

### `_sensor_handle(self, desc: SensorDescriptor) -> _LocalSensorHandle`

### `_actuator_handle(self, desc: ActuatorDescriptor) -> _LocalActuatorHandle`

## class `_Http` *(internal)*

Minimal JSON client for a LAN Thoth node's local API.

### `__init__(self, base_url: str, token: Optional[str] = None, timeout: int = 15)`

### `get_json(self, path: str, params: Optional[dict] = None) -> Any`

### `post_json(self, path: str, body: Optional[dict] = None) -> Any`

## class `_LanSensorHandle(SensorHandle)` *(internal)*

Streams samples from a LAN node's tail endpoint.

### `__init__(self, http: _Http, sensor: Sensor)`

### `info(self) -> Sensor`

`@property`

### `stream(self, max_samples: Optional[int] = None, poll_s: float = 0.1) -> Iterator[SensorSample]`

## class `_LanActuatorHandle` *(internal)*

Executes commands on a LAN node's actuator via the local API.

### `__init__(self, http: _Http, descriptor: ActuatorDescriptor)`

### `info(self) -> ActuatorDescriptor`

`@property`

### `descriptor(self) -> ActuatorDescriptor`

`@property`

### `execute(self, command) -> ActionResult`

### `supports(self, operation: str) -> bool`

### `close(self) -> None`

## class `LanDevice(DeviceHandle)`

A Thoth node reachable on the LAN via its authenticated local API.

### `__init__(self, host: str, port: int = 5000, token: Optional[str] = None, timeout: int = 15)`

### `info(self) -> Device`

`@property`

### `sensors(self) -> List[Sensor]`

### `sensor_descriptors(self) -> List[SensorDescriptor]`

### `sensor(self, sensor_id_or_type: str) -> SensorHandle`

### `actuators(self) -> List[ActuatorDescriptor]`

### `actuator(self, actuator_id_or_kind: str) -> _LanActuatorHandle`

### `status(self) -> Dict[str, Any]`

### `location(self) -> Dict[str, Any]`

This node's self-resolved public geo (postal code, city).

### `captures(self) -> List[Dict[str, Any]]`

### `predict(self, label: str, confidence: float = 1.0) -> Dict[str, Any]`

## Functions

### `local(host: Optional[str] = None, port: int = 5000, token: Optional[str] = None, **kwargs: Any) -> DeviceHandle`

Connect to local sensing.

``local()`` → in-process adapters on this machine.
``local("rpi1.local")`` → LAN node via authenticated local API.

### `lan(host: str, port: int = 5000, token: Optional[str] = None, timeout: int = 15) -> LanDevice`

Connect to a Thoth node on the LAN by hostname/IP.

``whispy.lan("rpi1.local", token=…)`` is identical to
``whispy.local("rpi1.local", …)`` but reads explicitly.
