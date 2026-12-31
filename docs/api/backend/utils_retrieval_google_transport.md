# `utils.retrieval.google_transport`

<small>`utils/retrieval/google_transport.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/google_transport.py)</small>

Dependency-safe Google REST transport.

This module deliberately sits outside ``utils.retrieval.tools``: that package's
``__init__`` eagerly imports ``calendar_tools``, which imports the calendar
selection helpers. Keeping the transport here lets those helpers import it at
module scope instead of resolving it inside a function to dodge the cycle.

Callers keep importing ``google_api_request`` / ``GoogleAPIError`` from
``utils.retrieval.tools.google_utils``; that module re-exports these names.

**`_RETRYABLE_STATUS_CODES`** = `{429, 500, 502, 503, 504}`

**`_MAX_RETRIES`** = `3`

**`_CALENDAR_PATH_RE`** = `re.compile('/calendars/[^/]+')`

**`_QUOTA_REASONS`** = `('ratelimitexceeded', 'userratelimitexceeded', 'quotaexceeded', 'dailylimitexceeded')`


## class `GoogleAPIError(Exception)`

Structured exception for Google API failures.

### `__init__(self, status_code: int, message: str)`

### `is_auth_error(self) -> bool`

`@property`

### `is_rate_limit(self) -> bool`

`@property`

### `is_permission_error(self) -> bool`

`@property`

### `is_quota_error(self) -> bool`

`@property`

Whether this failure is provider quota, not a revoked permission.

### `is_retryable(self) -> bool`

`@property`

## Functions

### `redacted_url(url: str) -> str`

Return `url` with any calendar identifier masked.

### `async google_api_request(method: str, url: str, access_token: str, params: Optional[Dict[str, Any]] = None, body: Optional[Dict[str, Any]] = None, allow_204: bool = False) -> Any`

Make a Google API request with automatic retry for transient failures.

Retries on 429 (rate limit) and 5xx (server errors) with exponential backoff.
Raises GoogleAPIError with status_code for structured error handling upstream.
Raises httpx.TimeoutException / httpx.ConnectError for network failures.
