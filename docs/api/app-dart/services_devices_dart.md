# `devices.dart`

<small>`services/devices.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices.dart)</small>

## enum `DeviceServiceStatus`

## enum `DeviceConnectionState`

## class `OmiFeatures`

Feature flags for Omi device capabilities
Must match the firmware definitions in features.h

## class `IDeviceServiceSubsciption`

## class `DeviceService`

### `_configureSavedReconnect(String id, bool enabled)`

### `_setManualDisconnect(String id, bool disconnected)`

### `reconnectSavedDevice(String trigger)`

### `requireStaleBondRecovery()`

### `clearStaleBondRecoveryRequirement()`

### `_connectToDevice(String id)`

### `subscribe(IDeviceServiceSubsciption subscription, Object context)`

### `unsubscribe(Object context)`

### `start()`

### `stop()`

### `stopDiscoverers()`

### `onStatusChanged(DeviceServiceStatus status)`

### `onDevices(List<BtDevice> devices)`

### `getFirstConnectedAt()`

### `_getStoredDevice(String id)`

### `_teardownConnection(String deviceId)`

### `forgetDevice(String deviceId)`
