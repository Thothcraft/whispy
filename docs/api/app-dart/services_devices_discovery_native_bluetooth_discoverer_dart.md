# `native_bluetooth_discoverer.dart`

<small>`services/devices/discovery/native_bluetooth_discoverer.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/discovery/native_bluetooth_discoverer.dart)</small>

## class `NativeBluetoothDiscoverer extends DeviceDiscoverer`

BLE discoverer backed by native platform APIs via Pigeon.
iOS: CoreBluetooth. Android: BluetoothLeScanner + CompanionDeviceManager.

### `stop()`

### `_isSupportedPeripheral(BlePeripheral p)`

### `_isThothRoom(BlePeripheral p)`

Room nodes (Room1) advertise a presence UUID + name. They are not BLE
pairing targets — detection feeds the room-setup flow. Scoped to
room names: the other fleet devices (thothBuds, thothWatch, the
thoth pendant) share the `thoth` prefix but must NOT land in the
room list — the auto-onboarder would try to BLE-provision them.
Hyphenated `thoth-*` names are room nodes per ble-contract
(`thoth-node`, `thoth-<hostname>`, unprovisioned `thoth-setup-*`);
`thoth-csi-*` is ESP32 and stays out. Fleet names without a hyphen
(thothWatch, thothBuds, thothNecklace) never match.

### `_isBee(BlePeripheral p)`

### `_isPlaud(BlePeripheral p)`

### `_isFieldy(BlePeripheral p)`

### `_isFriendPendant(BlePeripheral p)`

### `_isLimitless(BlePeripheral p)`

### `_isOmi(BlePeripheral p)`

### `_hasService(BlePeripheral p, String serviceUuid)`

### `_peripheralToDevice(BlePeripheral p)`
