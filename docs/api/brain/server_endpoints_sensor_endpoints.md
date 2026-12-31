# `server.endpoints.sensor_endpoints`

<small>`server/endpoints/sensor_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/sensor_endpoints.py)</small>

Sensor Management Endpoints for Thoth Device (Raspberry Pi with Sense HAT).

This module handles all sensor-related operations including:
- Real-time sensor data collection
- Sensor control and configuration
- Historical data retrieval
- WebSocket streaming for live data

## class `SensorData(BaseModel)`

Current sensor readings from Sense HAT.

- **`temperature`** = `float`
- **`humidity`** = `float`
- **`pressure`** = `float`
- **`orientation`** = `Dict[str, float]`
- **`acceleration`** = `Dict[str, float]`
- **`compass`** = `float`
- **`timestamp`** = `datetime`
- **`device_id`** = `str`

## class `SensorControl(BaseModel)`

Control which sensors are active.

- **`temperature`** = `bool`
- **`humidity`** = `bool`
- **`pressure`** = `bool`
- **`motion`** = `bool`
- **`compass`** = `bool`

## class `SensorHistoryQuery(BaseModel)`

Query parameters for sensor history.

- **`device_id`** = `Optional[str]`
- **`start_time`** = `Optional[datetime]`
- **`end_time`** = `Optional[datetime]`
- **`limit`** = `int`
- **`offset`** = `int`
- **`sensor_types`** = `Optional[List[str]]`

## Functions

### `async broadcast_sensor_data(data: SensorData)`

Broadcast sensor data to all connected WebSocket clients.

### `async get_current_sensor_data(device_id: str = Query('thoth-001', description='Device ID'))`

`@router.get('/sensors/current', response_model=SensorData)`

Get the latest sensor readings from a Thoth device.

Returns real-time data from Sense HAT including:
- Temperature, humidity, pressure
- Motion (orientation, acceleration)
- Compass heading

### `async control_sensors(device_id: str, control: SensorControl)`

`@router.post('/sensors/control', response_model=StandardResponse)`

Toggle individual sensors on/off for a device.

Allows selective enabling/disabling of:
- Temperature sensor
- Humidity sensor
- Pressure sensor
- Motion sensors (IMU)
- Compass

### `async sensor_stream(websocket: WebSocket, device_id: str = 'thoth-001')`

`@router.websocket('/sensors/stream')`

WebSocket endpoint for live sensor data streaming.

Provides real-time sensor updates at configurable intervals.
Clients receive JSON messages with current sensor readings.

### `async get_sensor_history(device_id: Optional[str] = Query(None, description='Filter by device ID'), limit: int = Query(100, ge=1, le=1000, description='Number of records to return'), offset: int = Query(0, ge=0, description='Pagination offset'), sensor_types: Optional[str] = Query(None, description='Comma-separated sensor types'), start_time: Optional[datetime] = Query(None, description='Start time for filtering'), end_time: Optional[datetime] = Query(None, description='End time for filtering'))`

`@router.get('/sensors/history', response_model=Dict[str, Any])`

Retrieve paginated historical sensor data.

Supports filtering by:
- Device ID
- Time range
- Sensor types
- Pagination (limit/offset)

### `async get_sensor_statistics(device_id: str = Query('thoth-001', description='Device ID'), period: str = Query('1h', description='Time period (1h, 24h, 7d, 30d)'))`

`@router.get('/sensors/stats', response_model=Dict[str, Any])`

Get aggregated sensor statistics for a device.

Returns min, max, average, and trends for each sensor type
over the specified time period.
