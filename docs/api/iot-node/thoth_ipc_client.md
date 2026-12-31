# `thoth.ipc.client`

<small>`thoth/ipc/client.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/ipc/client.py)</small>

CLI → daemon IPC over the authenticated loopback local API.

## class `DaemonUnavailable(RuntimeError)`

## class `DaemonClient`

Thin client for the daemon's local API.

### `__init__(self, config: Optional[ConfigStore] = None, port: Optional[int] = None, timeout: int = 10)`

### `get(self, path: str) -> Any`

### `post(self, path: str, body: Optional[dict] = None) -> Any`

### `status(self) -> Dict[str, Any]`

### `is_running(self) -> bool`

**Internal methods**

### `_req(self, method: str, path: str, body: Optional[dict] = None) -> Any`
