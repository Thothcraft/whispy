# `server.sensors.sensor_microphone`

<small>`server/sensors/sensor_microphone.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/sensors/sensor_microphone.py)</small>

Microphone Sensor Implementation.

Supports audio capture from connected microphones.

## class `MicrophoneSensor(BaseSensor)`

Microphone sensor for audio capture.

Decorators: `register_sensor`

- **`sensor_type`** = `SensorType.MICROPHONE`
- **`sensor_name`** = `'Microphone'`
- **`sensor_description`** = `'Audio capture from connected microphones'`
- **`version`** = `'1.0.0'`

### `__init__(self)`

### `get_capabilities(cls) -> SensorCapabilities`

`@classmethod`

### `get_config_options(cls) -> List[Dict[str, Any]]`

`@classmethod`

### `async detect(self) -> List[SensorDevice]`

Detect available microphones.

### `async connect(self, device_id: str) -> bool`

### `async disconnect(self) -> bool`

### `async capture(self, config: CollectionConfig) -> CollectionResult`
