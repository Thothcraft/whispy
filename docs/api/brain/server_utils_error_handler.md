# `server.utils.error_handler`

<small>`server/utils/error_handler.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/utils/error_handler.py)</small>

Structured error handling utilities.

## class `ErrorCode(str, Enum)`

Standardized error codes for the API.

- **`INVALID_TOKEN`** = `'AUTH_1001'`
- **`TOKEN_EXPIRED`** = `'AUTH_1002'`
- **`INSUFFICIENT_PERMISSIONS`** = `'AUTH_1003'`
- **`USER_NOT_FOUND`** = `'AUTH_1004'`
- **`INVALID_CREDENTIALS`** = `'AUTH_1005'`
- **`INVALID_INPUT`** = `'VALIDATION_1101'`
- **`MISSING_REQUIRED_FIELD`** = `'VALIDATION_1102'`
- **`INVALID_FILE_TYPE`** = `'VALIDATION_1103'`
- **`FILE_TOO_LARGE`** = `'VALIDATION_1104'`
- **`INVALID_DATE_RANGE`** = `'VALIDATION_1105'`
- **`RESOURCE_NOT_FOUND`** = `'RESOURCE_1201'`
- **`RESOURCE_ALREADY_EXISTS`** = `'RESOURCE_1202'`
- **`RESOURCE_IN_USE`** = `'RESOURCE_1203'`
- **`RESOURCE_LOCKED`** = `'RESOURCE_1204'`
- **`RESOURCE_EXPIRED`** = `'RESOURCE_1205'`
- **`DATABASE_CONNECTION_ERROR`** = `'DB_1301'`
- **`DATABASE_TIMEOUT`** = `'DB_1302'`
- **`DATABASE_CONSTRAINT_ERROR`** = `'DB_1303'`
- **`FILE_NOT_FOUND`** = `'FILE_1401'`
- **`FILE_UPLOAD_FAILED`** = `'FILE_1402'`
- **`FILE_DELETE_FAILED`** = `'FILE_1403'`
- **`FILE_CORRUPTED`** = `'FILE_1404'`
- **`STORAGE_QUOTA_EXCEEDED`** = `'FILE_1405'`
- **`NETWORK_TIMEOUT`** = `'NETWORK_1501'`
- **`SERVICE_UNAVAILABLE`** = `'NETWORK_1502'`
- **`RATE_LIMIT_EXCEEDED`** = `'NETWORK_1503'`
- **`TRAINING_FAILED`** = `'ML_1601'`
- **`MODEL_NOT_FOUND`** = `'ML_1602'`
- **`INSUFFICIENT_DATA`** = `'ML_1603'`
- **`MODEL_CORRUPTED`** = `'ML_1604'`
- **`INTERNAL_SERVER_ERROR`** = `'SYSTEM_1701'`
- **`SERVICE_MAINTENANCE`** = `'SYSTEM_1702'`
- **`CONFIGURATION_ERROR`** = `'SYSTEM_1703'`

## class `ErrorResponse(BaseModel)`

Standardized error response format.

- **`success`** = `bool`
- **`error_code`** = `str`
- **`message`** = `str`
- **`details`** = `Optional[Dict[str, Any]]`
- **`timestamp`** = `float`
- **`request_id`** = `Optional[str]`

## class `APIError(Exception)`

Custom API error with structured information.

### `__init__(self, error_code: ErrorCode, message: str, status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR, details: Optional[Dict[str, Any]] = None, request_id: Optional[str] = None)`

## Functions

### `create_error_response(error_code: ErrorCode, message: str, details: Optional[Dict[str, Any]] = None, request_id: Optional[str] = None) -> ErrorResponse`

Create a standardized error response.

### `handle_api_error(error: APIError) -> HTTPException`

Convert APIError to HTTPException with structured response.

### `auth_error(message: str = 'Authentication failed', details: Optional[Dict[str, Any]] = None) -> APIError`

Create authentication error.

### `validation_error(message: str = 'Invalid input', details: Optional[Dict[str, Any]] = None) -> APIError`

Create validation error.

### `not_found_error(resource: str, identifier: str = '') -> APIError`

Create not found error.

### `file_error(error_code: ErrorCode, message: str, details: Optional[Dict[str, Any]] = None) -> APIError`

Create file-related error.

### `database_error(error_code: ErrorCode, message: str, details: Optional[Dict[str, Any]] = None) -> APIError`

Create database-related error.
