# `room_ble.dart`

<small>`thoth/room_ble.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/room_ble.dart)</small>

## class `RoomBle`

### `isRoomPeripheral(BlePeripheral p)`

Room-node name/UUID match — ble-contract names are `room*`,
`thoth-node`, `thoth-<hostname>` and the unprovisioned beacon
`thoth-setup-<id6>`. Hyphenated `thoth-*` minus `thoth-csi-*` (ESP32)
covers all of them; hyphen-less fleet names (thothWatch, thothBuds,
thothNecklace) stay out. Mirrors `_isThothRoom` in
native_bluetooth_discoverer.dart — keep in sync.

### `_connectOnce(String uuid, Duration timeout)`

### `_readJson(String charUuid)`

### `wifiNetworks()`

[{ssid, signal, security}] — networks the node's radio sees.

### `forgetWifi()`

Drop the node's saved Wi-Fi profile — state returns to idle and the
node needs re-provisioning. Lets the phone change/drop Wi-Fi over BLE.

### `watchPeer(String uuid)`

Watch a saved peer for native auto-connects — when the saved-
reconnect machinery links its advert, [attach] grabs the ready
connection and fires [onAutoReady].

### `unwatchPeer()`

### `_autoAttach(String uuid)`

### `attach(String uuid)`

Adopt a link native saved-reconnect already established — same
post-connect setup as [connect] minus the GATT connect itself.

### `disconnect()`
