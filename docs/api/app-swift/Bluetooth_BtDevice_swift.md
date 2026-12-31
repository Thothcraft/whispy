# `BtDevice.swift`

<small>`Bluetooth/BtDevice.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/BtDevice.swift)</small>

## struct `BtDevice : Identifiable, Codable, Equatable`

Represents a discovered or connected Bluetooth device
Ported from: omi/app/lib/backend/schema/bt_device/bt_device.dart

## extension `BtDevice`

### `checkingForOpenGlass(services: [CBService])`

Update device type to OpenGlass if image streaming is available
Call this after service discovery to detect OpenGlass devices

## extension `BtDevice`

## extension `BtDevice`

### `saveAsPairedDevice()`

Save this device as the paired device
