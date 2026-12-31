# `server.sensors.sensor_csi`

<small>`server/sensors/sensor_csi.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/sensors/sensor_csi.py)</small>

CSI (Channel State Information) Sensor Implementation.

Supports WiFi CSI data collection from ESP32 devices.

## class `CSISensor(BaseSensor)`

CSI sensor for WiFi Channel State Information collection.

Decorators: `register_sensor`

- **`sensor_type`** = `SensorType.CSI`
- **`sensor_name`** = `'WiFi CSI'`
- **`sensor_description`** = `'Channel State Information from ESP32 devices'`
- **`version`** = `'1.0.0'`

### `__init__(self)`

### `get_capabilities(cls) -> SensorCapabilities`

`@classmethod`

### `get_config_options(cls) -> List[Dict[str, Any]]`

`@classmethod`

### `async detect(self) -> List[SensorDevice]`

Detect available ESP32 CSI devices on serial ports.

### `async connect(self, device_id: str) -> bool`

Connect to an ESP32 CSI device.

### `async disconnect(self) -> bool`

Disconnect from the CSI device.

### `async capture(self, config: CollectionConfig) -> CollectionResult`

Capture CSI data according to configuration.

**Internal methods**

### `_is_valid_csi_line(self, line: str) -> bool`

Check if line contains valid CSI data.

### `_parse_csi_line(self, line: str) -> Optional[Dict[str, Any]]`

Parse a CSI data line.

### `_save_csv(self, filepath: str, samples: List[Dict])`

Save samples to CSV file.

### `_save_json(self, filepath: str, samples: List[Dict])`

Save samples to JSON file.
