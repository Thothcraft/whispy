# `utils.retrieval.tools.integration_base`

<small>`utils/retrieval/tools/integration_base.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/integration_base.py)</small>

## Functions

### `resolve_config_uid(config: Optional[Dict[str, Any]]) -> Tuple[Optional[str], Optional[str]]`

### `get_integration_checked(uid: str, key: str, connection_name: str, not_connected_msg: str, error_prefix: str) -> Tuple[Optional[Dict[str, Any]], Optional[str]]`

### `get_access_token_checked(integration: Optional[Dict[str, Any]], missing_msg: str) -> Tuple[Optional[str], Optional[str]]`

### `cap_limit(value: int, cap: int) -> int`

### `ensure_capped(value: int, cap: int, warn_msg: str) -> int`

### `parse_iso_with_tz(field_name: str, value: Optional[str], tz_required_msg: str) -> Tuple[Optional[datetime], Optional[str]]`

### `prepare_access(config: Optional[Dict[str, Any]], provider_key: str, provider_label: str, not_connected_msg: str, missing_token_msg: str, error_prefix: str) -> Tuple[Optional[str], Optional[Dict[str, Any]], Optional[str], Optional[str]]`

### `retry_on_auth(call_fn: Callable[..., Any], call_kwargs: Dict[str, Any], refresh_fn: Callable[..., Any], uid: str, integration: Dict[str, Any], expired_msg: str, markers: Tuple[str, ...] = ('Authentication failed', '401', 'token may be expired', 'token may be expired or invalid')) -> Tuple[Any, Optional[str]]`

### `async retry_on_auth_async(call_fn: Callable[..., Awaitable[Any]], call_kwargs: Dict[str, Any], refresh_fn: Callable[..., Awaitable[Any]], uid: str, integration: Dict[str, Any], expired_msg: str, markers: Tuple[str, ...] = ('Authentication failed', '401', 'token may be expired', 'token may be expired or invalid')) -> Tuple[Any, Optional[str]]`
