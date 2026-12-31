# `native_ble_transport.dart`

<small>`services/devices/transports/native_ble_transport.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/transports/native_ble_transport.dart)</small>

## class `NativeBleTransport extends DeviceTransport implements CaptureSubscriptionErrors`

BLE transport backed by native platform APIs via Pigeon.
Uses the intent-based manageDevice/unmanageDevice API.
Native owns the connection lifecycle (retry, reconnect, bonding).
This transport is long-lived

### `_connect()`

### `disconnect()`

### `isConnected()`

### `ping()`

### `requestBond()`

### `getCharacteristicStream(String serviceUuid, String characteristicUuid)`

### `identical(subscriptionFailures[key], failure))`

### `_hasCharacteristic(String serviceUuid, String characteristicUuid)`

### `_logOperationTimeout(String op, String characteristicUuid)`

### `readCharacteristic(String serviceUuid, String characteristicUuid)`

### `writeCharacteristic(String serviceUuid, String characteristicUuid, List<int> data)`

### `dispose()`

### `_updateState(DeviceTransportState newState)`

### `_closeAllStreams()`

### `_addToStream(String serviceUuid, String characteristicUuid, List<int> data)`

### `_handleConnectionState(bool connected, String? error)`

### `_handleDeviceReady(List<BleService> services)`

### `_subscribeActiveCharacteristics()`

### `_resubscribeAfterReconnect(List<BleService> services)`

### `_handleCharacteristicValue(String serviceUuid, String characteristicUuid, Uint8List value)`

### `_ingressOwnershipChanged()`

### `_armAudioLivenessWatch()`

### `_onAudioLivenessTimeout()`
