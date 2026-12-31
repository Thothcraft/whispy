# `DeviceType.swift`

<small>`Bluetooth/DeviceType.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/DeviceType.swift)</small>

## struct `OmiFeatures : OptionSet`

Feature flags for Omi device capabilities
Must match the firmware definitions in features.h
Ported from: omi/app/lib/services/devices.dart

## enum `ImageOrientation : Int, CaseIterable`

Image orientation for OpenGlass camera
Ported from: omi/app/lib/backend/schema/bt_device/bt_device.dart

## enum `DeviceType : String, CaseIterable, Codable`

Supported BLE device types
Ported from: omi/app/lib/backend/schema/bt_device/bt_device.dart

## enum `BleAudioCodec : Int, CaseIterable, Codable`

BLE audio codecs supported by devices
Ported from: omi/app/lib/backend/schema/bt_device/bt_device.dart
