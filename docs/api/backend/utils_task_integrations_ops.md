# `utils.task_integrations_ops`

<small>`utils/task_integrations_ops.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_integrations_ops.py)</small>

Task integration operations — external API calls and OAuth token management.

Lives in utils/ so auto-sync (task_sync) and the HTTP router share one implementation
without violating the utils → routers import hierarchy.

**`OAUTH_CONFIGS`** = `{'todoist': {'name': 'Todoist'}, 'asana': {'name': 'Asana'}, 'google_tasks': {'name': 'Google Tasks'}, 'clickup': {'name`


## Functions

### `get_http_client() -> httpx.AsyncClient`

Get or create the HTTP client instance.

### `async close_http_client()`

Close the HTTP client and cleanup resources.

### `async refresh_oauth_token(uid: str, app_key: str, integration: dict, client: Optional[httpx.AsyncClient] = None) -> dict`

### `async ensure_valid_oauth_token(uid: str, app_key: str, integration: dict, refresh_if_missing_expires_at: bool = False, client: Optional[httpx.AsyncClient] = None) -> dict`

### `async perform_request_with_token_retry(uid: str, app_key: str, integration: dict, request_fn: Callable, client: Optional[httpx.AsyncClient] = None, raise_resend_errors: bool = False) -> Tuple[Any, dict, Optional[Exception]]`

Run ``request_fn`` and retry once after an OAuth refresh on 401.

With ``raise_resend_errors`` a returned error means the refresh failed
before any resend, and a failed resend raises, so a create caller can treat
it as possibly accepted rather than as never sent.

### `async create_task_internal(uid: str, app_key: str, integration: dict, title: str, description: Optional[str] = None, due_date: Optional[datetime] = None, client: Optional[httpx.AsyncClient] = None) -> dict`

Create task in external service. Used by API endpoint and auto-sync.

Returns:
    dict: {"success": bool, "external_task_id": str, "error": str, "error_code": str}

## Internal functions

### `_build_refresh_request(app_key: str, refresh_token: str) -> dict`

### `async _due_date_in_user_zone(uid: str, due_date: datetime) -> datetime`
