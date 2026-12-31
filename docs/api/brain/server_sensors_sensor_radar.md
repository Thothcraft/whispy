# `server.sensors.sensor_radar`

<small>`server/sensors/sensor_radar.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/sensors/sensor_radar.py)</small>

Radar (mmWave) Sensor Implementation.

Supports millimeter-wave radar data collection for presence detection.

## class `RadarSensor(BaseSensor)`

mmWave radar sensor for presence and motion detection.

Decorators: `register_sensor`

- **`sensor_type`** = `SensorType.RADAR`
- **`sensor_name`** = `'mmWave Radar'`
- **`sensor_description`** = `'Millimeter-wave radar for presence detection'`
- **`version`** = `'1.0.0'`

### `__init__(self)`

### `get_capabilities(cls) -> SensorCapabilities`

`@classmethod`

### `get_config_options(cls) -> List[Dict[str, Any]]`

`@classmethod`

### `async detect(self) -> List[SensorDevice]`

Detect available radar devices.

### `async connect(self, device_id: str) -> bool`

### `async disconnect(self) -> bool`

### `async capture(self, config: CollectionConfig) -> CollectionResult`

**Internal methods**

### `_parse_radar_line(self, line: str) -> Optional[Dict[str, Any]]`
