# `server.endpoints.models`

<small>`server/endpoints/models.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/models.py)</small>

Request/Response models for all endpoints.

## class `DeviceBase(BaseModel)`

- **`device_id`** = `str`
- **`device_name`** = `Optional[str]`
- **`device_type`** = `Optional[str]`

### `validate_device_id(cls, v: str) -> str`

`@validator('device_id')`

## class `DeviceFileInfo(BaseModel)`

File info sent from device during registration and heartbeat.

- **`name`** = `str`
- **`size`** = `Optional[int]`
- **`created`** = `Optional[str]`
- **`modified`** = `Optional[str]`
- **`type`** = `Optional[str]`
- **`data_type`** = `Optional[str]`
- **`minute_files`** = `Optional[int]`
- **`label`** = `Optional[str]`
- **`labels`** = `Optional[List[str]]`
- **`occupancy`** = `Optional[Dict[str, Any]]`
- **`progress`** = `Optional[Dict[str, Any]]`
- **`model_predictions`** = `Optional[List[Dict[str, Any]]]`
- **`upload`** = `Optional[Dict[str, Any]]`

## class `DeviceHeartbeatRequest(BaseModel)`

- **`device_id`** = `str`
- **`device_name`** = `Optional[str]`
- **`device_type`** = `Optional[str]`
- **`device_hostname`** = `Optional[str]`
- **`ip_address`** = `Optional[str]`
- **`capabilities`** = `Optional[Dict[str, Any]]`
- **`hardware_info`** = `Optional[Dict[str, Any]]`
- **`files`** = `Optional[List[DeviceFileInfo]]`
- **`inventory_revision`** = `Optional[int]`
- **`inventory_timestamp`** = `Optional[str]`
- **`inventory_complete`** = `bool`
- **`battery_level`** = `Optional[int]`
- **`wifi_connected`** = `Optional[bool]`
- **`collection_active`** = `Optional[bool]`
- **`online`** = `Optional[bool]`
- **`current_app`** = `Optional[str]`
- **`current_page`** = `Optional[str]`
- **`current_url`** = `Optional[str]`
- **`focused`** = `Optional[bool]`

### `validate_device_id(cls, v)`

`@validator('device_id')`

## class `DeviceLogoutRequest(DeviceBase)`

## class `DeviceRegisterRequest(BaseModel)`

- **`device_id`** = `str`
- **`device_name`** = `Optional[str]`
- **`device_type`** = `str`
- **`hardware_info`** = `Optional[Dict[str, Any]]`
- **`ip_address`** = `Optional[str]`
- **`files`** = `Optional[List[DeviceFileInfo]]`

### `validate_device_id(cls, v)`

`@validator('device_id')`

### `validate_ip_address(cls, v)`

`@validator('ip_address')`

## class `DevicePairingStartRequest(BaseModel)`

- **`device_id`** = `str`
- **`device_name`** = `Optional[str]`
- **`device_type`** = `str`
- **`hardware_info`** = `Optional[Dict[str, Any]]`

### `validate_pairing_device_id(cls, value)`

`@validator('device_id')`

## class `DevicePairingClaimRequest(BaseModel)`

- **`code`** = `str`

### `validate_pairing_code(cls, value)`

`@validator('code')`

## class `DeviceStatusRequest(BaseModel)`

- **`status`** = `str`
- **`battery_level`** = `Optional[int]`
- **`wifi_connected`** = `Optional[bool]`
- **`collection_active`** = `Optional[bool]`

### `validate_status(cls, v)`

`@validator('status')`

### `validate_battery_level(cls, v)`

`@validator('battery_level')`

## class `DataUploadRequest(BaseModel)`

- **`device_id`** = `str`
- **`data_type`** = `str`
- **`data`** = `List[Dict[str, Any]]`
- **`timestamp`** = `Optional[str]`

### `validate_device_id(cls, v)`

`@validator('device_id')`

### `validate_data(cls, v)`

`@validator('data')`

### `validate_data_type(cls, v)`

`@validator('data_type')`

## class `FileUploadRequest(BaseModel)`

- **`filename`** = `str`
- **`content_type`** = `str`
- **`content`** = `str`
- **`size`** = `int`
- **`file_hash`** = `Optional[str]`
- **`is_base64_encoded`** = `bool`

## class `FileUploadSimpleRequest(BaseModel)`

- **`filename`** = `str`
- **`content`** = `str`
- **`content_type`** = `Optional[str]`
- **`device_id`** = `Optional[str]`
- **`is_base64`** = `bool`
- **`metadata`** = `Optional[Dict[str, Any]]`

### `validate_filename(cls, v)`

`@validator('filename')`

### `validate_content(cls, v)`

`@validator('content')`

### `validate_device_id(cls, v)`

`@validator('device_id')`

## class `LoginRequest(BaseModel)`

- **`username`** = `str`
- **`password`** = `str`

### `validate_username(cls, v)`

`@validator('username')`

### `validate_password(cls, v)`

`@validator('password')`

## class `RegisterRequest(BaseModel)`

- **`username`** = `str`
- **`password`** = `str`
- **`email`** = `str`
- **`phone_number`** = `int`

### `validate_username(cls, v)`

`@validator('username')`

### `validate_password(cls, v)`

`@validator('password')`

### `validate_email(cls, v)`

`@validator('email')`

## class `TokenResponse(BaseModel)`

- **`access_token`** = `str`
- **`token_type`** = `str`
- **`expires_in`** = `int`
- **`user_id`** = `int`
- **`username`** = `str`

## class `RegisterResponse(BaseModel)`

- **`success`** = `bool`
- **`user_id`** = `int`
- **`username`** = `str`
- **`message`** = `str`

## class `UserResponse(BaseModel)`

- **`userId`** = `int`
- **`username`** = `str`
- **`email`** = `str`
- **`phone_number`** = `int`
- **`created_at`** = `str`

## class `QueryRequest(BaseModel)`

- **`query`** = `str`
- **`chat_id`** = `Optional[str]`
- **`context`** = `Optional[Dict[str, Any]]`

### `validate_query(cls, v)`

`@validator('query')`

## class `QueryResponse(BaseModel)`

- **`success`** = `bool`
- **`query_id`** = `int`
- **`response`** = `str`
- **`chat_id`** = `str`
- **`timestamp`** = `str`

## class `HealthCheckResponse(BaseModel)`

- **`status`** = `str`
- **`timestamp`** = `str`
- **`version`** = `str`
- **`environment`** = `str`

## class `StandardResponse(BaseModel)`

- **`success`** = `bool`
- **`message`** = `str`
- **`data`** = `Optional[Dict[str, Any]]`

## class `CaptureSettings(BaseModel)`

- **`labels`** = `List[str]`
- **`sensors`** = `Dict[str, bool]`
- **`chunk_seconds`** = `float`
- **`system_mode`** = `str`
- **`sleep_study_enabled`** = `bool`
- **`revision`** = `int`
- **`updated_at`** = `Optional[str]`

## class `DeviceResponse(StandardResponse)`

- **`device_id`** = `str`
- **`device_name`** = `Optional[str]`
- **`ip_address`** = `Optional[str]`
- **`pending_uploads`** = `Optional[List[str]]`
- **`pending_deployments`** = `Optional[List[Dict[str, Any]]]`
- **`capture_settings`** = `Optional[CaptureSettings]`

## class `DataUploadResponse(StandardResponse)`

- **`upload_id`** = `str`
- **`device_id`** = `str`
- **`data_count`** = `int`

## class `FileUploadResponse(StandardResponse)`

- **`file_id`** = `int`
- **`filename`** = `str`
- **`size`** = `int`

## class `PaginatedResponse(BaseModel)`

- **`success`** = `bool`
- **`count`** = `int`
- **`has_more`** = `bool`
