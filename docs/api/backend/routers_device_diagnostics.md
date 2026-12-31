# `routers.device_diagnostics`

<small>`routers/device_diagnostics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/device_diagnostics.py)</small>

Explicit support upload and admin-only retrieval of BLE diagnostic bundles.

**`MAX_BUNDLE_BYTES`** = `4 * 1024 * 1024`

**`MAX_ENCODED_BYTES`** = `(MAX_BUNDLE_BYTES + 2) // 3 * 4`

**`MAX_REQUEST_BYTES`** = `MAX_ENCODED_BYTES + 1024`

**`TICKET_PATTERN`** = `re.compile('^[0-9A-F]{12}$')`


## class `BoundedBodyRoute(APIRoute)`

Reject oversized uploads while ASGI is still delivering the request body.

### `get_route_handler(self)`

## class `DiagnosticsUpload(BaseModel)`

- **`bundle_base64`** = `str`

## class `DiagnosticsReceipt(BaseModel)`

- **`ticket`** = `str`

## class `DiagnosticsBundle(BaseModel)`

- **`bundle`** = `dict[str, Any]`

## Functions

### `async upload_device_diagnostics(payload: DiagnosticsUpload, uid: str = Depends(upload_uid)) -> DiagnosticsReceipt`

`@router.post('/v1/mobile/device-diagnostics', response_model=DiagnosticsReceipt, status_code=201)`

### `async read_device_diagnostics(ticket: str, admin: str = Depends(_admin_key)) -> DiagnosticsBundle`

`@router.get('/v1/admin/device-diagnostics/{ticket}', response_model=DiagnosticsBundle, tags=['admin'])`

## Internal functions

### `_admin_key(x_admin_key: str = Header(..., alias='X-Admin-Key'), x_admin_user: str | None = Header(None, alias='X-Admin-User')) -> str`
