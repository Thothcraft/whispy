# `FrameDeviceConnection.swift`

<small>`Bluetooth/Connections/FrameDeviceConnection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Connections/FrameDeviceConnection.swift)</small>

## class `FrameDeviceConnection : BaseDeviceConnection`

Device connection implementation for Brilliant Labs Frame devices
Note: Frame devices use a proprietary SDK with Lua scripting.
This implementation provides basic BLE fallback functionality.
Full Frame SDK support would require the native Frame SDK for macOS.
Ported from: omi/app/lib/services/devices/frame_connection.dart
