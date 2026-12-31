# `thoth.bluetooth.backend`

<small>`thoth/bluetooth/backend.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/bluetooth/backend.py)</small>

BlueZ backend for the BLE subsystem — bleak (observer + central)
with dbus-next reserved for the peripheral/GATT role (Phase 3).

Everything here is import-guarded: ``bleak``/``dbus_next`` are optional
hardware deps, so the module loads on any platform and reports
``available() == False`` instead of raising.

## class `BackendUnavailable(RuntimeError)`

Raised when the requested BLE backend role can't run here.

## class `Advertisement`

Normalized BLE advertisement (backend-agnostic).

Decorators: `dataclass`

- **`address`** = `str`
- **`rssi`** = `int`
- **`ts`** = `float`
- **`tx_power`** = `Optional[int]`
- **`addr_type`** = `str`
- **`name`** = `Optional[str]`
- **`service_uuids`** = `List[str]`

## class `CentralHandle`

A live central-role connection (backend-agnostic).

Decorators: `dataclass`

- **`client`** = `Any`
- **`address`** = `str`

### `connected(self) -> bool`

`@property`

## class `BleakBackend`

Real BlueZ access via bleak.

``adapter`` selects the host controller ("hci0"…); None lets BlueZ
pick. All methods are async — the subsystem owns the loop.

### `__init__(self, adapter: Optional[str] = None)`

### `available() -> bool`

`@staticmethod`

### `peripheral_supported() -> bool`

`@staticmethod`

### `adapter_name(default: str = 'hci0') -> str`

`@staticmethod`

### `async scan_start(self, on_adv) -> None`

### `async scan_stop(self) -> None`

### `async connect(self, address: str) -> CentralHandle`

Central role — one BleakClient to a peripheral.

### `async subscribe(self, handle: CentralHandle, char_uuid: str, on_data) -> None`

### `async write_char(self, handle: CentralHandle, char_uuid: str, data: bytes) -> None`

### `async read_char(self, handle: CentralHandle, char_uuid: str) -> bytes`

### `async disconnect(self, handle: Optional[CentralHandle]) -> None`

## class `NullBackend`

No BLE here — used on non-BlueZ hosts and in tests.

### `available() -> bool`

`@staticmethod`

### `peripheral_supported() -> bool`

`@staticmethod`

### `adapter_name(default: str = 'hci0') -> str`

`@staticmethod`

### `async scan_start(self, on_adv) -> None`

### `async scan_stop(self) -> None`

### `async connect(self, address: str) -> CentralHandle`

### `async subscribe(self, handle, char_uuid, on_data) -> None`

### `async write_char(self, handle, char_uuid, data) -> None`

### `async disconnect(self, handle) -> None`

## Functions

### `default_backend(adapter: Optional[str] = None)`

Pick the real backend when BLE is present, else the null one.

## Internal functions

### `_bleak_importable() -> bool`

### `_dbus_next_importable() -> bool`

### `_bluez_tools() -> bool`
