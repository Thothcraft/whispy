# `bee_connection.dart`

<small>`services/devices/connectors/bee_connection.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/connectors/bee_connection.dart)</small>

## class `BeeDeviceConnection extends CustomDeviceConnection`

### `parseResponse(List<int> data)`

### `processAudioPacket(List<int> data)`

### `millivoltsToPercentage(int millivolts, bool isCharging)`

Interpolates battery percentage from millivolts using the Bee LiPo calibration curve.

### `parseBatteryResponse(List<int> payload)`

### `_queryFirmwareVersion()`

### `sendFirmwareCommand()`

### `getDeviceInfo()`
