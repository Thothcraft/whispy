# `server.sensors.sensor_camera`

<small>`server/sensors/sensor_camera.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/sensors/sensor_camera.py)</small>

Camera Sensor Implementation.

Supports image and video capture from connected cameras.

## class `CameraSensor(BaseSensor)`

Camera sensor for image and video capture.

Decorators: `register_sensor`

- **`sensor_type`** = `SensorType.CAMERA`
- **`sensor_name`** = `'Camera'`
- **`sensor_description`** = `'Image and video capture from connected cameras'`
- **`version`** = `'1.0.0'`

### `__init__(self)`

### `get_capabilities(cls) -> SensorCapabilities`

`@classmethod`

### `get_config_options(cls) -> List[Dict[str, Any]]`

`@classmethod`

### `async detect(self) -> List[SensorDevice]`

Detect available cameras.

### `async connect(self, device_id: str) -> bool`

Connect to a camera.

### `async disconnect(self) -> bool`

Disconnect from the camera.

### `async capture(self, config: CollectionConfig) -> CollectionResult`

Capture images or video according to configuration.

**Internal methods**

### `async _capture_images(self, config: CollectionConfig) -> tuple`

Capture images at intervals.

### `async _capture_video(self, config: CollectionConfig) -> tuple`

Capture video for specified duration.
