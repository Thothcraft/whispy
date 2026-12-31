# `whispy-sensor-sensehat.whispy_sensor_sensehat`

<small>`whispy-sensor-sensehat/whispy_sensor_sensehat/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-sensehat/whispy_sensor_sensehat/__init__.py)</small>

Sense HAT sensor adapter — one HAT, five logical sensors.

A single Sense HAT exposes multiple physical/logical streams::

    imu          orientation + accel/gyro vectors
    temperature  °C
    humidity     %RH
    pressure     mbar
    joystick     direction events

Each is a separate :class:`SensorDescriptor` sharing the HAT's stable
hardware id (``rpi-sensehat``), so inventory shows physical instances::

    imu-a1b2  temperature-a1b2  humidity-a1b2  pressure-a1b2  joystick-a1b2

The Pi 3B+ stays lightweight: no torch, no whisper, no OpenCV.

**`HARDWARE_ID`** = `'rpi-sensehat'`

**`_MODALITIES`** = `('imu', 'temperature', 'humidity', 'pressure', 'joystick')`


## class `_SenseHatHandle(SensorHandle)` *(internal)*

Streams one modality from the shared Sense HAT.

- **`_UNITS`** = `{'temperature': {'value': '°C'}, 'humidity': {'value': '%RH'}, 'pressure': {'value': 'mbar'}, 'imu': {'accel': 'g', 'gyr`

### `__init__(self, hat, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `info(self)`

`@property`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

### `latest(self) -> Optional[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_read(self) -> Any`

## class `SenseHatSensorAdapter(SensorAdapter)`

Discovers a Sense HAT and exposes its five sensor streams.

### `__init__(self)`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[SensorDescriptor]`

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None) -> _SenseHatHandle`

### `health(self) -> HealthReport`

### `close(self) -> None`

**Internal methods**

### `_get_hat(self)`

## Internal functions

### `_sense_hat()`
