# `utils.other.timeout`

<small>`utils/other/timeout.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/timeout.py)</small>

## class `TimeoutMiddleware(BaseHTTPMiddleware)`

### `__init__(self, app: ASGIApp, methods_timeout: Optional[Mapping[str, object]] = None, paths_timeout: Optional[Mapping[str, object]] = None) -> None`

### `async dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response`

**Internal methods**

### `_get_timeout_from_env(env_var: str, default: float) -> float`

`@staticmethod`

### `_parse_methods_timeout(methods_timeout: Mapping[str, object]) -> Dict[str, float]`

`@staticmethod`

### `_parse_paths_timeout(paths_timeout: Mapping[str, object]) -> Dict[str, float]`

`@staticmethod`
