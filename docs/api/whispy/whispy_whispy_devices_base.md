# `whispy.whispy.devices.base`

<small>`whispy/whispy/devices/base.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/devices/base.py)</small>

Device abstraction — same interface for local and remote nodes (§7.4).

## class `SensorHandle(ABC)`

A streamable observation source on a device (§4).

### `info(self) -> Sensor`

`@property` `@abstractmethod`

Static sensor contract.

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

`@abstractmethod`

Yield real samples; raises on disconnect/authorization errors.

### `latest(self) -> Optional[SensorSample]`

## class `DeviceHandle(ABC)`

A Thoth node — local (same machine/LAN) or remote (via Brain).

### `info(self) -> Device`

`@property` `@abstractmethod`

Device contract.

### `sensors(self) -> List[Sensor]`

`@abstractmethod`

Sensor inventory (physical instances, not modalities).

### `sensor(self, sensor_id_or_type: str) -> SensorHandle`

`@abstractmethod`

Resolve a sensor by id, name, or unambiguous modality.

### `sources(self) -> List[Sensor]`

All observation sources (physical sensors + context sources).

### `source(self, source_id_or_type: str) -> SensorHandle`

Resolve an observation source by id, name, or modality.

Convenience resolution: succeeds automatically only when exactly
one compatible source exists; raises
:class:`~whispy.errors.AmbiguousSourceError` when several match
and :class:`~whispy.errors.SourceNotFoundError` when none do.

### `sensor_descriptors(self) -> List[SensorDescriptor]`

Physical sensor descriptors when the device exposes them.

### `actuators(self) -> List[ActuatorDescriptor]`

Actuator inventory (empty when the device has none).

### `actuator(self, actuator_id_or_kind: str)`

Resolve an actuator by id, name, or unambiguous kind.

### `status(self) -> Dict[str, Any]`
