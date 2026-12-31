# `server.utils.logging_utils`

<small>`server/utils/logging_utils.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/utils/logging_utils.py)</small>

Logging Utilities Module

This module provides specialized logging functions to standardize
and enhance the logging across the entire server application.

## Functions

### `get_logger(name: str = None) -> logging.Logger`

Return a configured logger with duplicate-handler protection.

Args:
    name: Optional child logger name.

### `log_server_lifecycle(event: str, details: Optional[Dict] = None) -> None`

Log server lifecycle events with detailed information.

Args:
    event (str): The lifecycle event (startup, shutdown, etc.)
    details (dict, optional): Additional details about the event

### `log_server_health() -> None`

Log server health metrics including CPU, memory, and threads.

### `log_request_start(endpoint: str, method: str = 'UNKNOWN', request = None, remote_addr: Optional[str] = None, user_id: Optional[int] = None)`

Log the start of a request with detailed information.

Args:
    endpoint (str): The API endpoint being accessed
    method (str): The HTTP method used
    request: The FastAPI Request object or None
    remote_addr (str, optional): The client's IP address
    user_id (int, optional): The ID of the authenticated user

### `log_request_payload(payload: Any, endpoint: str) -> None`

Log details about the request payload.

Args:
    endpoint: The API endpoint being accessed

### `log_validation(field: str, value: Any, valid: bool, endpoint: str) -> None`

Log field validation results.

Args:
    field (str): The field being validated
    value (any): The value being validated (will be truncated if string)
    valid (bool): Whether validation passed
    endpoint (str): The API endpoint being accessed

### `log_error(msg: str, exc: Optional[Exception] = None, context: Optional[Dict] = None, endpoint: Optional[str] = None) -> None`

Log an error with optional exception and context.

Args:
    msg: Error message
    exc: Optional exception that caused the error
    context: Additional context about the error
    endpoint: Optional API endpoint where the error occurred

### `log_response(status_code: int, response: Any, endpoint: str) -> None`

Log the response being sent back to the client.

Args:
    status_code: HTTP status code
    response: The response data
    endpoint: The API endpoint that was called

### `log_ai_call(query: str, model: str, endpoint: str) -> None`

Log when an AI query is made.

Args:
    query: The user's query
    model: The AI model being used
    endpoint: The API endpoint handling the query

### `log_ai_response(response: str, endpoint: str) -> None`

Log the AI's response.

Args:
    response: The AI's response
    endpoint: The API endpoint that handled the query

### `log_something(something: Any, endpoint: str) -> None`

Generic logging function for miscellaneous information.

Args:
    something: The thing to log
    endpoint: The API endpoint where this is being logged from

### `log_file_operation(operation: str, file_path: str, success: bool, details: Optional[Dict[str, Any]] = None, endpoint: Optional[str] = None) -> None`

Log file operations with details.

Args:
    operation: Type of file operation (e.g., 'read', 'write', 'delete')
    file_path: Path to the file being operated on
    success: Whether the operation was successful
    details: Additional details about the operation
    endpoint: Optional API endpoint where the operation was initiated
