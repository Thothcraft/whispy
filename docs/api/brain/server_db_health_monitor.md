# `server.db_health_monitor`

<small>`server/db_health_monitor.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/db_health_monitor.py)</small>

Database Health Monitor Service

Provides continuous monitoring and automatic recovery for database connections.
This service runs in the background to ensure database connectivity is maintained.

## class `DatabaseHealthMonitor`

Monitors database health and performs automatic recovery.

### `__init__(self, check_interval: int = 60, max_failures: int = 3)`

### `async start_monitoring(self)`

Start the background health monitoring task.

### `async stop_monitoring(self)`

Stop the background health monitoring task.

### `get_status(self) -> Dict`

Get current monitor status and recent history.

### `async force_health_check(self) -> Dict`

Force an immediate health check.

**Internal methods**

### `async _monitor_loop(self)`

Main monitoring loop.

### `async _check_database_health(self)`

Perform a single health check.

### `async _attempt_recovery(self)`

Attempt to recover database connection.

## Functions

### `async start_database_health_monitor()`

Start the global database health monitor.

### `async stop_database_health_monitor()`

Stop the global database health monitor.

### `get_database_health_status() -> Dict`

Get the current database health status.

### `async force_database_health_check() -> Dict`

Force a database health check.
