# `server.sensors.data_collector`

<small>`server/sensors/data_collector.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/sensors/data_collector.py)</small>

Data Collector - Unified interface for sensor data collection.

Provides a high-level interface for collecting data from multiple sensors
with advanced configuration options.

## class `CollectionJob`

Represents a data collection job.

Decorators: `dataclass`

- **`job_id`** = `str`
- **`sensor_type`** = `SensorType`
- **`device_id`** = `str`
- **`config`** = `CollectionConfig`
- **`status`** = `str`
- **`result`** = `Optional[CollectionResult]`
- **`created_at`** = `datetime`
- **`started_at`** = `Optional[datetime]`
- **`completed_at`** = `Optional[datetime]`
- **`error`** = `Optional[str]`

## class `DataCollector`

Unified data collector for all sensor types.

Provides:
- Device detection and management
- Configurable collection jobs
- Multi-sensor simultaneous collection
- Progress tracking and callbacks

### `__init__(self)`

### `async detect_sensors(self) -> List[SensorDevice]`

Detect all available sensors.

### `list_sensor_types(self) -> List[Dict[str, Any]]`

List all supported sensor types with capabilities.

### `get_config_options(self, sensor_type: str) -> List[Dict[str, Any]]`

Get configuration options for a sensor type.

### `create_collection_job(self, sensor_type: str, device_id: str, config: Dict[str, Any]) -> CollectionJob`

Create a new collection job.

Args:
    sensor_type: Type of sensor (camera, csi, imu, etc.)
    device_id: ID of the device to use
    config: Collection configuration
    
Returns:
    CollectionJob instance

### `async start_collection(self, job_id: str) -> CollectionResult`

Start a collection job.

Args:
    job_id: ID of the job to start
    
Returns:
    CollectionResult when complete

### `async stop_collection(self, job_id: str) -> bool`

Stop a running collection job.

### `get_job_status(self, job_id: str) -> Optional[Dict[str, Any]]`

Get status of a collection job.

### `list_jobs(self, status: Optional[str] = None) -> List[Dict[str, Any]]`

List all collection jobs.

## Functions

### `get_data_collector() -> DataCollector`

Get the global data collector instance.

### `create_data_collector(sensor_type: str, config: Dict[str, Any], device_id: Optional[str] = None) -> CollectionJob`

Convenience function to create a data collection job.

Args:
    sensor_type: Type of sensor
    config: Collection configuration
    device_id: Optional device ID (auto-detect if not provided)
    
Returns:
    CollectionJob instance
