# `server.main`

<small>`server/main.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/main.py)</small>

**`APP_TITLE`** = `'AI-Powered Backend API'`

**`APP_DESCRIPTION`** = `'\nA FastAPI-based backend service\n'`

**`APP_VERSION`** = `'1.0.0'`

**`API_PREFIX`** = `'/api'`

**`ALLOWED_ORIGINS`** = `['http://localhost:3000', 'http://localhost:3001', 'http://localhost:3002', 'http://localhost:5000', 'http://127.0.0.1:5`

**`ALLOWED_ORIGIN_REGEX`** = `'^https?:\\/\\/(([a-zA-Z0-9-]+\\.)*(thothcraft\\.com|thothcraft\\.org|vercel\\.app|local)|localhost|127\\.0\\.0\\.1)(:\\`

**`_ORIGIN_REGEX`** = `re.compile(ALLOWED_ORIGIN_REGEX)`


## class `RequestIdFormatter(logging.Formatter)`

### `format(self, record)`

## class `RequestIdFilter(logging.Filter)`

### `__init__(self, request_id = 'NO_REQUEST_ID')`

### `filter(self, record)`

## Functions

### `custom_openapi()`

### `async custom_swagger_ui_html()`

`@app.get('/api-docs', include_in_schema=False)`

### `async redoc_html()`

`@app.get('/api-redoc', include_in_schema=False)`

### `async global_logging_middleware(request: Request, call_next)`

`@app.middleware('http')`

Middleware that logs every request and response with latency.

### `async root()`

`@app.get('/')`

### `async health()`

`@app.get('/health')`

### `async options_handler(path: str, request: Request)`

`@app.options('/{path:path}')`

Handle CORS preflight requests for all paths.

## Internal functions

### `_origin_allowed(origin: Optional[str]) -> bool`

Single source of truth for CORS origin checks (middleware + OPTIONS).
