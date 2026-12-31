# `FriendPendantConnection.swift`

<small>`Bluetooth/Connections/FriendPendantConnection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Connections/FriendPendantConnection.swift)</small>

## class `FriendPendantConnection : BaseDeviceConnection`

Device connection implementation for Friend Pendant devices
Uses LC3 codec at 16 kHz with 10ms frames (30 bytes per frame)
Packets contain 3 frames (90 bytes LC3 data + 5 bytes footer = 95 bytes total)
Ported from: omi/app/lib/services/devices/friend_pendant_connection.dart
