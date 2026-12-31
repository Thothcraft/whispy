# `server.schemas.files`

<small>`server/schemas/files.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/schemas/files.py)</small>

Pydantic models for file and device management.

## class `FileType(str, Enum)`

Supported file types.

- **`DOCUMENT`** = `'document'`
- **`IMAGE`** = `'image'`
- **`AUDIO`** = `'audio'`
- **`VIDEO`** = `'video'`
- **`ARCHIVE`** = `'archive'`
- **`OTHER`** = `'other'`

## class `FileUploadResponse(BaseModel)`

Response model for file uploads.

- **`message`** = `str`
- **`file_id`** = `int`
- **`size`** = `int`
- **`hash`** = `str`
- **`filename`** = `str`
- **`content_type`** = `Optional[str]`

Nested classes: `Config`

## class `FileInfo(BaseModel)`

Detailed information about a file.

- **`id`** = `int`
- **`name`** = `str`
- **`size`** = `int`
- **`content_type`** = `Optional[str]`
- **`hash`** = `str`
- **`file_type`** = `FileType`
- **`uploaded_at`** = `datetime`
- **`is_public`** = `bool`
- **`metadata`** = `Dict[str, Any]`

Nested classes: `Config`

## class `FileListResponse(BaseModel)`

Response model for listing files.

- **`files`** = `List[FileInfo]`
- **`total`** = `int`
- **`page`** = `int`
- **`page_size`** = `int`

## class `FileUpdateRequest(BaseModel)`

Request model for updating file metadata.

- **`name`** = `Optional[str]`
- **`is_public`** = `Optional[bool]`
- **`metadata`** = `Optional[Dict[str, Any]]`

## class `DeviceType(str, Enum)`

Supported device types.

- **`WEB`** = `'web'`
- **`MOBILE`** = `'mobile'`
- **`DESKTOP`** = `'desktop'`
- **`TABLET`** = `'tablet'`
- **`IOT`** = `'iot'`
- **`OTHER`** = `'other'`

## class `DeviceStatus(str, Enum)`

Device status values.

- **`ONLINE`** = `'online'`
- **`OFFLINE`** = `'offline'`
- **`AWAY`** = `'away'`
- **`BUSY`** = `'busy'`
- **`DND`** = `'dnd'`

## class `DeviceInfo(BaseModel)`

Information about a user's device.

- **`id`** = `str`
- **`name`** = `str`
- **`type`** = `DeviceType`
- **`status`** = `DeviceStatus`
- **`last_seen`** = `datetime`
- **`ip_address`** = `Optional[str]`
- **`user_agent`** = `Optional[str]`
- **`app_version`** = `Optional[str]`
- **`os`** = `Optional[str]`
- **`model`** = `Optional[str]`
- **`is_current`** = `bool`

Nested classes: `Config`

## class `DeviceListResponse(BaseModel)`

Response model for listing user devices.

- **`devices`** = `List[DeviceInfo]`
- **`current_device_id`** = `Optional[str]`

## class `DeviceHeartbeatRequest(BaseModel)`

Request model for device heartbeat.

- **`device_id`** = `str`
- **`device_name`** = `Optional[str]`
- **`device_type`** = `Optional[DeviceType]`
- **`current_app`** = `Optional[str]`
- **`current_page`** = `Optional[str]`
- **`current_url`** = `Optional[HttpUrl]`
- **`metadata`** = `Dict[str, Any]`
