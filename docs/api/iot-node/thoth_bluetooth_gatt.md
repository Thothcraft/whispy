# `thoth.bluetooth.gatt`

<small>`thoth/bluetooth/gatt.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/bluetooth/gatt.py)</small>

GATT server for BLE commissioning — BlueZ peripheral role via D-Bus.

BlueZ's ``GattManager1`` expects a D-Bus object tree: a root
implementing ``ObjectManager``, ``GattService1`` objects, and
``GattCharacteristic1`` objects with ``ReadValue``/``WriteValue``/
``StartNotify``. Pairing it with ``LEAdvertisingManager1`` makes the
node discoverable while unprovisioned — the phone writes credentials,
the daemon answers notifications over a status characteristic.

Import-guarded: ``dbus_next`` is a hardware dep; the module loads
everywhere and raises :class:`BackendUnavailable` only on use.

**`BLUEZ`** = `'org.bluez'`

**`GATT_MANAGER`** = `'org.bluez.GattManager1'`

**`GATT_SERVICE`** = `'org.bluez.GattService1'`

**`GATT_CHAR`** = `'org.bluez.GattCharacteristic1'`

**`LE_ADV_MANAGER`** = `'org.bluez.LEAdvertisingManager1'`

**`LE_ADVERTISEMENT`** = `'org.bluez.LEAdvertisement1'`

**`OBJECT_MANAGER`** = `'org.freedesktop.DBus.ObjectManager'`

**`SVC_UUID`** = `'a0630100-01c4-4d1e-9b2f-0011778899aa'`

**`CHAR_CONFIGURE`** = `'a0630101-01c4-4d1e-9b2f-0011778899aa'`

**`CHAR_STATUS`** = `'a0630102-01c4-4d1e-9b2f-0011778899aa'`

**`CHAR_SCAN`** = `'a0630103-01c4-4d1e-9b2f-0011778899aa'`

**`CHAR_DEVICE_ID`** = `'a0630104-01c4-4d1e-9b2f-0011778899aa'`

**`CHAR_NODE_INFO`** = `'a0630105-01c4-4d1e-9b2f-0011778899aa'`


## class `_CharacteristicMixin` *(internal)*

Shared plumbing for GattCharacteristic1 objects.

**Internal methods**

### `_dbus_value(self, payload: Any) -> Any`

## class `GattApplication`

Object tree + registration. Constructed on the BLE asyncio loop
(``await app.register()``); callbacks stay synchronous callables so
the provisioning manager stays thread-agnostic.

### `__init__(self, name: str, device_id: str, on_configure: Callable[[Dict[str, Any]], None], on_scan: Optional[Callable[[], List[Dict[str, Any]]]] = None, get_status: Optional[Callable[[], Dict[str, Any]]] = None, node_info: Optional[Callable[[], Dict[str, Any]]] = None, extra_service_uuids: Optional[List[str]] = None)`

### `async register(self, adapter: str = 'hci0') -> None`

Export objects, register the app + advertisement with BlueZ.

### `notify_status(self) -> None`

Push a status-characteristic notification to centrals.

### `async unregister(self) -> None`

**Internal methods**

### `_build(self)`

### `_managed_objects(self) -> Dict[str, Any]`

### `_on_configure_write(self, raw: bytes) -> None`

## Internal functions

### `_require_dbus_next()`
