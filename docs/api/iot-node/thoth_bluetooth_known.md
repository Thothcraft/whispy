# `thoth.bluetooth.known`

<small>`thoth/bluetooth/known.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/bluetooth/known.py)</small>

Known BLE device map — the node's enrolled/bonded identities.

Records are keyed by the *node-scoped* address hash (HMAC of the raw
MAC under ``ble_salt``), so the store is stable across restarts and the
raw MAC stays local. ``subject`` is what leaves the node in
observations — ``device:<uuid>`` for enrolled devices — never a MAC.

## class `KnownDeviceStore`

JSON-backed map: addr-hash → enrolled device record.

### `__init__(self, path: Path)`

### `enroll(self, addr_hash: str, address: str, *, kind: str = 'device', name: Optional[str] = None, device_id: Optional[str] = None, attributes: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Bind an addr-hash to a stable internal device identity.

### `unenroll(self, addr_hash: str) -> bool`

### `get(self, addr_hash: str) -> Optional[Dict[str, Any]]`

### `list(self) -> List[Dict[str, Any]]`

### `touch(self, addr_hash: str, ts: Optional[float] = None) -> None`

Refresh last_seen for an enrolled device (cheap path, still
serialized — enrollment state drives subject identity).

**Internal methods**

### `_load(self) -> Dict[str, Any]`

### `_save(self) -> None`
