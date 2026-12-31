# `server.sensors.sensor_imu`

<small>`server/sensors/sensor_imu.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/sensors/sensor_imu.py)</small>

IMU (Inertial Measurement Unit) Sensor Implementation.

Supports accelerometer and gyroscope data collection.

## class `IMUSensor(BaseSensor)`

IMU sensor for accelerometer and gyroscope data.

Decorators: `register_sensor`

- **`sensor_type`** = `SensorType.IMU`
- **`sensor_name`** = `'IMU'`
- **`sensor_description`** = `'Inertial Measurement Unit (accelerometer, gyroscope)'`
- **`version`** = `'1.0.0'`

### `__init__(self)`

### `get_capabilities(cls) -> SensorCapabilities`

`@classmethod`

### `get_config_options(cls) -> List[Dict[str, Any]]`

`@classmethod`

### `async detect(self) -> List[SensorDevice]`

Detect available IMU devices.

### `async connect(self, device_id: str) -> bool`

Connect to an IMU device.

### `async disconnect(self) -> bool`

### `async capture(self, config: CollectionConfig) -> CollectionResult`

Capture IMU data.

**Internal methods**

### `_parse_imu_line(self, line: str) -> Optional[Dict[str, Any]]`

### `_save_csv(self, filepath: str, samples: List[Dict])`

### `_save_json(self, filepath: str, samples: List[Dict])`
