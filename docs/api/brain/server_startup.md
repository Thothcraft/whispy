# `server.startup`

<small>`server/startup.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/startup.py)</small>

Application startup utilities.

Handles initialization of background services like database health monitoring.

## Functions

### `async async_db_init()`

Async wrapper for database initialization.

### `async lifespan(app: FastAPI)`

`@asynccontextmanager`

Application lifespan manager.

Handles startup and shutdown events for the FastAPI application.

### `create_app_with_lifespan() -> FastAPI`

Create FastAPI app with lifespan management.

Returns:
    FastAPI: Application instance with lifespan events configured
