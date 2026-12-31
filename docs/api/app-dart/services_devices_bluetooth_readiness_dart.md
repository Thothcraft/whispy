# `bluetooth_readiness.dart`

<small>`services/devices/bluetooth_readiness.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/bluetooth_readiness.dart)</small>

## enum `BluetoothAdapterState`

## enum `BluetoothUse`

## class `BluetoothGuidance`

A user-actionable adapter problem. Permissions and radio power are distinct:
a granted Bluetooth permission does not mean the adapter is switched on.

## class `BluetoothAdapterUnavailableException implements Exception`

Thrown after guidance has been published so callers cannot mistake a blocked
connection attempt for a successfully created transport.

## class `BluetoothReadiness extends ChangeNotifier`

Shared adapter readiness boundary for BLE discovery and connection attempts.

Native callbacks are treated as updates, while every user-visible operation
queries the authoritative native state immediately before it starts. This
avoids relying on a startup callback that can arrive before Dart is ready.

### `parse(String value) => switch (value)`

### `ensureReady(BluetoothUse use)`

Returns false and publishes one deduplicated guidance event when BLE is
unavailable. Call this directly before beginning a BLE operation.

### `_currentPermissionState(BluetoothUse use)`

### `requestEnable(BluetoothUse use)`

Android opens the platform enable prompt. iOS reports false; its dialog
explains that the user must switch Bluetooth on outside the app.

### `dismissGuidance(int id)`

### `_onNativeStateChanged(String value)`

### `dispose()`
