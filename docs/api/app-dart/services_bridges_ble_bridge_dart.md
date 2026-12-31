# `ble_bridge.dart`

<small>`services/bridges/ble_bridge.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/bridges/ble_bridge.dart)</small>

## class `BleBridge implements BleFlutterApi`

Singleton bridge that implements BleFlutterApi (Pigeon) and dispatches
native BLE events to registered listeners (NativeBleTransport instances).

### `onSavedReconnect(String peripheralUuid, int attempt, String result, int disconnectedMs)`

### `setNativeIngressOwner(String deviceId, bool authorized)`

### `_invalidateIngress(String key)`

### `_notifyIngressListeners()`

### `onCaptureHealth(String peripheralUuid, String snapshot)`

### `addPeripheralDiscoveredListener(void Function(BlePeripheral peripheral) listener)`

Registers a discovery listener that coexists with other consumers.
Returns a disposer so a finished scan cannot leave a stale listener.

### `addBluetoothStateListener(void Function(String state) listener)`

Registers a listener for adapter-state changes without taking ownership of
the bridge's other BLE callbacks. Returns a disposer so short-lived UI and
service consumers cannot leave stale listeners behind.

### `addScanBlockedListener(void Function(String reason) listener)`

Android scan attempts that returned before discovery started.

### `registerRssiCallback(String peripheralUuid, RssiUpdateCallback callback)`

### `unregisterRssiCallback(String peripheralUuid)`

### `_unregisterPeripheral(String key)`

### `onBluetoothStateChanged(String state)`

### `onScanBlocked(String reason)`

### `onPeripheralDiscovered(BlePeripheral peripheral)`

### `onDeviceReady(String peripheralUuid, List<BleService> services)`

### `onPeripheralDisconnected(String peripheralUuid, String? error)`

### `onRssiUpdate(String peripheralUuid, int rssi)`

### `onStateRestored(List<String> peripheralUuids)`

### `onBatchRecordingFinalized(String fileName)`
