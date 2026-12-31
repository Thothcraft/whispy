# `whispy.whispy.cloud.devices`

<small>`whispy/whispy/cloud/devices.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/cloud/devices.py)</small>

Device registry — a client's view of paired Thoth nodes.

Pulls ``/v1/devices`` from Brain (canonical contract) and caches each
node's advertised compute capability. LAN reachability is probed
lazily — a device is never assumed online from its registry entry.

## class `DeviceRegistry`

### `__init__(self, brain_url: str = '', token: str = '', fetcher: Optional[Callable[[], List[Dict[str, Any]]]] = None)`

### `refresh(self) -> List[Dict[str, Any]]`

### `list(self) -> List[Dict[str, Any]]`

### `get(self, device_id: str) -> Optional[Dict[str, Any]]`

### `probe(self, device_id: str, timeout: float = 3.0) -> Dict[str, Any]`

Live-probe a node's local API health (LAN only).

**Internal methods**

### `_fetch(self) -> List[Dict[str, Any]]`
