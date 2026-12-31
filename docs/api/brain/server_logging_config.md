# `server.logging_config`

<small>`server/logging_config.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/logging_config.py)</small>

Enhanced logging configuration for debugging and monitoring.

**`LOGGING_CONFIG`** = `{'version': 1, 'disable_existing_loggers': False, 'formatters': {'detailed': {'format': '[{asctime}] {levelname} [{name}`


## class `DatabaseConnectionLogger`

Monitor database connection health.

### `__init__(self)`

### `log_connection_created(self)`

Log when a new connection is created.

### `log_connection_closed(self)`

Log when a connection is closed.

### `log_connection_error(self, error: Exception)`

Log database connection errors.

### `get_stats(self)`

Get connection statistics.

## Functions

### `setup_logging()`

Configure logging with the above configuration.

### `get_logger(name: str) -> logging.Logger`

Get a logger instance with the specified name.

### `log_performance(func_name: str = None)`

Decorator to log function performance.

### `log_request_details(request, response = None, error = None)`

Log detailed request information.
