# `server.sensors.base`

<small>`server/sensors/base.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/sensors/base.py)</small>

Base classes and registry for sensor devices.

This module defines the base class and registry pattern for all sensor types.

## class `SensorType(str, Enum)`

Types of supported sensors.

- **`CAMERA`** = `'camera'`
- **`CSI`** = `'csi'`
- **`IMU`** = `'imu'`
- **`RADAR`** = `'radar'`
- **`MICROPHONE`** = `'microphone'`
- **`GENERIC`** = `'generic'`

## class `CollectionMode(str, Enum)`

Data collection modes.

- **`SINGLE`** = `'single'`
- **`INTERVAL`** = `'interval'`
- **`CONTINUOUS`** = `'continuous'`
- **`TRIGGERED`** = `'triggered'`

## class `SensorCapabilities`

Capabilities of a sensor device.

Decorators: `dataclass`

- **`sensor_type`** = `SensorType`
- **`name`** = `str`
- **`description`** = `str`
- **`supported_modes`** = `List[CollectionMode]`
- **`supported_formats`** = `List[str]`
- **`max_sample_rate`** = `float`
- **`min_sample_rate`** = `float`
- **`supports_labels`** = `bool`
- **`supports_streaming`** = `bool`
- **`config_options`** = `List[Dict[str, Any]]`

## class `CollectionConfig`

Configuration for data collection.

Decorators: `dataclass`

- **`mode`** = `CollectionMode`
- **`labels`** = `List[str]`
- **`output_format`** = `str`
- **`interval_seconds`** = `float`
- **`total_captures`** = `int`
- **`duration_seconds`** = `float`
- **`sample_rate_hz`** = `float`
- **`output_directory`** = `str`
- **`filename_prefix`** = `str`
- **`auto_label`** = `bool`
- **`resolution`** = `tuple`
- **`fps`** = `int`
- **`audio_channels`** = `int`
- **`audio_sample_rate`** = `int`

### `to_dict(self) -> Dict[str, Any]`

## class `CollectionResult`

Result from a data collection session.

Decorators: `dataclass`

- **`success`** = `bool`
- **`sensor_type`** = `SensorType`
- **`files_created`** = `List[str]`
- **`total_samples`** = `int`
- **`duration_seconds`** = `float`
- **`labels_used`** = `List[str]`
- **`metadata`** = `Dict[str, Any]`
- **`errors`** = `List[str]`
- **`started_at`** = `Optional[datetime]`
- **`completed_at`** = `Optional[datetime]`

## class `SensorDevice`

Represents a detected sensor device.

Decorators: `dataclass`

- **`device_id`** = `str`
- **`sensor_type`** = `SensorType`
- **`name`** = `str`
- **`description`** = `str`
- **`is_connected`** = `bool`
- **`capabilities`** = `Optional[SensorCapabilities]`
- **`metadata`** = `Dict[str, Any]`

## class `BaseSensor(ABC)`

Base class for all sensor implementations.

All sensors must inherit from this class and implement:
- detect(): Detect available devices
- connect(): Connect to a device
- capture(): Capture data
- get_capabilities(): Return sensor capabilities

- **`sensor_type`** = `SensorType`
- **`sensor_name`** = `str`
- **`sensor_description`** = `str`
- **`version`** = `str`

### `__init__(self)`

### `async detect(self) -> List[SensorDevice]`

`@abstractmethod`

Detect available sensor devices.

Returns:
    List of detected SensorDevice instances

### `async connect(self, device_id: str) -> bool`

`@abstractmethod`

Connect to a specific device.

Args:
    device_id: ID of the device to connect to
    
Returns:
    True if connection successful

### `async disconnect(self) -> bool`

`@abstractmethod`

Disconnect from the current device.

### `async capture(self, config: CollectionConfig) -> CollectionResult`

`@abstractmethod`

Capture data according to configuration.

Args:
    config: Collection configuration
    
Returns:
    CollectionResult with captured data info

### `get_capabilities(cls) -> SensorCapabilities`

`@classmethod`

Get sensor capabilities.

### `get_config_options(cls) -> List[Dict[str, Any]]`

`@classmethod`

Get configuration options for this sensor.

### `stop_collection(self)`

Signal to stop ongoing collection.

### `get_status(self) -> Dict[str, Any]`

Get current sensor status.

## class `SensorRegistry`

Registry for sensor implementations.

- **`_sensors`** = `Dict[SensorType, Type[BaseSensor]]`
- **`_instances`** = `Dict[SensorType, BaseSensor]`

### `register(cls, sensor_class: Type[BaseSensor])`

`@classmethod`

Register a sensor implementation.

### `get(cls, sensor_type: SensorType) -> Optional[Type[BaseSensor]]`

`@classmethod`

Get a sensor class by type.

### `get_instance(cls, sensor_type: SensorType) -> Optional[BaseSensor]`

`@classmethod`

Get or create a sensor instance.

### `async detect_all_sensors(cls) -> List[SensorDevice]`

`@classmethod`

Detect all available sensors across all types.

### `list_sensors(cls) -> List[Dict[str, Any]]`

`@classmethod`

List all registered sensor types with capabilities.

## Functions

### `register_sensor(cls: Type[BaseSensor]) -> Type[BaseSensor]`

Decorator to register a sensor.
