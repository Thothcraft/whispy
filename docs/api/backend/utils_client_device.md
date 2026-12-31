# `utils.client_device`

<small>`utils/client_device.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/client_device.py)</small>

Stable per-install client device identity (provenance only).

Contract (see backend/docs/memory/domain_model.md):
  client_device_id = "{platform}_{hash}"
  hash = first 8 hex chars of sha256(stable per-install id)
  Headers: X-Device-Id-Hash + X-App-Platform (+ optional X-App-Version)
  Absent headers => unknown device (all fields nullable).

## class `DeviceScopeValidationError(ValueError)`

Invalid device_scope query value.

## class `DeviceScopeRequest`

Resolved device-scope filter for canonical memory reads.

Decorators: `dataclass(frozen=True)`

- **`device_scope`** = `str`
- **`client_device_id`** = `Optional[str]`

### `resolve_from_headers(cls, *, device_scope: str = 'all', client_device_id: Optional[str] = None, x_app_platform: Optional[str] = None, x_device_id_hash: Optional[str] = None) -> 'DeviceScopeRequest'`

`@classmethod`

**Internal methods**

### `_normalize_device_scope(device_scope: str) -> str`

`@staticmethod`

## class `ClientDeviceContext`

Decorators: `dataclass(frozen=True)`

- **`client_device_id`** = `Optional[str]`
- **`platform`** = `Optional[str]`
- **`device_hash`** = `Optional[str]`
- **`app_version`** = `Optional[str]`

## Functions

### `build_client_device_id(platform: Optional[str], device_hash: Optional[str]) -> Optional[str]`

### `resolve_client_device(*, x_app_platform: Optional[str] = None, x_device_id_hash: Optional[str] = None, x_app_version: Optional[str] = None) -> ClientDeviceContext`

### `resolve_client_device_from_request(request: Request) -> ClientDeviceContext`

### `resolve_client_device_from_headers(headers: Mapping[str, str]) -> ClientDeviceContext`

### `resolve_client_device_from_websocket_auth_message(message: Mapping[str, Any]) -> ClientDeviceContext`

Resolve web capture provenance sent in the first WebSocket auth message.

Browsers cannot attach arbitrary headers to a WebSocket upgrade. The web
listen client therefore sends its stable device hash beside the Firebase
token in the already-required first auth message. Platform is fixed to
``web`` rather than trusting a browser-provided platform value.
