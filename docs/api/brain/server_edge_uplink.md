# `server.edge_uplink`

<small>`server/edge_uplink.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/edge_uplink.py)</small>

Edge Brain → cloud uplink daemon.

Holds a persistent outbound WebSocket to the cloud Brain's node channel
(``/v1/node/ws``) and serves this Brain's local API through it. Once the
device is paired, an owner reaches every local endpoint from any network via
``POST {cloud}/v1/nodes/{device_id}/api {method, path, body}`` — no inbound
ports, no private IP.

Pairing (first run, or after a revoked credential): the daemon calls
``/api/device/pairing/start``, prints the 8-character claim code to the log
and writes it to ``THOTH_PAIRING_CODE_FILE`` for the local dashboard /
printed-label flow, then polls ``/api/device/pairing/status`` until the
owner claims the code in the app. The resulting device JWT is stored in
``THOTH_UPLINK_STATE`` (0600) and survives restarts.

Env:
  THOTH_CLOUD_URL          cloud Brain base URL   (default https://api.thothcraft.com)
  THOTH_EDGE_LOCAL_URL     local Brain base URL   (default http://127.0.0.1:8000)
  THOTH_EDGE_ACCESS_KEY    local Brain key used to mint the local session
  THOTH_UPLINK_STATE       state file             (default /data/uplink-state.json)
  THOTH_PAIRING_CODE_FILE  where the claim code is published for the user
  THOTH_DEVICE_NAME        device display name    (default thoth-edge-<host>)

**`CLOUD_URL`** = `os.getenv('THOTH_CLOUD_URL', 'https://api.thothcraft.com').rstrip('/')`

**`LOCAL_URL`** = `os.getenv('THOTH_EDGE_LOCAL_URL', 'http://127.0.0.1:8000').rstrip('/')`

**`ACCESS_KEY`** = `os.getenv('THOTH_EDGE_ACCESS_KEY', '').strip()`

**`STATE_FILE`** = `Path(os.getenv('THOTH_UPLINK_STATE', '/data/uplink-state.json'))`

**`CODE_FILE`** = `Path(os.getenv('THOTH_PAIRING_CODE_FILE', str(STATE_FILE.parent / 'pairing-code.txt')))`

**`DEVICE_NAME`** = `os.getenv('THOTH_DEVICE_NAME') or f'thoth-edge-{socket.gethostname()[:24]}'`

**`DEVICE_ID_OVERRIDE`** = `os.getenv('THOTH_DEVICE_ID', '').strip()`

**`PAIRING_POLL_S`** = `3.0`

**`SESSION_TTL_S`** = `10 * 3600`

**`REQUEST_TIMEOUT_S`** = `25`

**`BACKOFF_MAX_S`** = `60.0`

**`MDNS_PORT`** = `int(os.getenv('THOTH_MDNS_PORT', os.getenv('THOTH_EDGE_PORT', '18000')))`


## class `_MdnsAdvertiser` *(internal)*

- **`SERVICE`** = `'_thothcraft._tcp.local.'`

### `__init__(self) -> None`

### `enabled(self) -> bool`

`@property`

### `async start(self) -> None`

### `async stop(self) -> None`

**Internal methods**

### `async _publish(self, code: Optional[str] = None, device_id: Optional[str] = None, paired: bool = False) -> None`

## class `_LocalProxy` *(internal)*

Forwards tunnel api_requests into the local Brain with a local session.

### `__init__(self) -> None`

### `async handle(self, frame: Dict[str, Any]) -> Dict[str, Any]`

**Internal methods**

### `_token(self) -> str`

### `_call(self, method: str, path: str, body: Any, token: Optional[str]) -> requests.Response`

## Functions

### `async main() -> None`

## Internal functions

### `_load_state() -> Dict[str, Any]`

### `_save_state(doc: Dict[str, Any]) -> None`

### `_post(path: str, payload: Dict[str, Any]) -> Dict[str, Any]`

### `_publish_code(code: str, device_id: str, expires_in: int) -> None`

### `_start_pairing(state: Dict[str, Any]) -> Dict[str, Any]`

### `async _ensure_pairing(state: Dict[str, Any], mdns: '_MdnsAdvertiser') -> Dict[str, Any]`

Resolve a device JWT — resuming a pending pairing when possible.

### `_mint_session() -> str`

### `async _tunnel_loop(state: Dict[str, Any]) -> None`
