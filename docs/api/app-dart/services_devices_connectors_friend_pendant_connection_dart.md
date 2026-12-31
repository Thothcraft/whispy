# `friend_pendant_connection.dart`

<small>`services/devices/connectors/friend_pendant_connection.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/connectors/friend_pendant_connection.dart)</small>

## class `FriendPendantDeviceConnection extends DeviceConnection`

Friend Pendant device connection
Uses LC3 codec at 16 kHz with 10ms frames (30 bytes per frame)
Packets contain 3 frames (90 bytes LC3 data + 5 bytes footer = 95 bytes total)

### `_processAudioPacket(List<int> data)`

Process audio packet by stripping the 5-byte footer

### `performRetrieveBatteryLevel()`

### `performCameraStartPhotoController()`

### `performCameraStopPhotoController()`

### `performSetLedDimRatio(int ratio)`

### `performSetMicGain(int gain)`

### `getDeviceInfo()`
