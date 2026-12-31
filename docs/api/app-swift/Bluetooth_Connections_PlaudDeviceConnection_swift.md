# `PlaudDeviceConnection.swift`

<small>`Bluetooth/Connections/PlaudDeviceConnection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Connections/PlaudDeviceConnection.swift)</small>

## class `PlaudDeviceConnection : BaseDeviceConnection`

Device connection implementation for PLAUD NotePin devices
Ported from: omi/app/lib/services/devices/plaud_connection.dart

### `handleNotification(_ data: [UInt8])`

Parses one physical notification. Kept internal so adapter-correlation
behavior can be verified without a real CoreBluetooth peripheral.

### `sendCommand(cmdId: Int, payload: [UInt8])`

### `getBatteryState() async -> (level: Int, isCharging: Bool)`

Get battery state including charging status
