# `LimitlessDeviceConnection.swift`

<small>`Bluetooth/Connections/LimitlessDeviceConnection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Connections/LimitlessDeviceConnection.swift)</small>

## class `LimitlessDeviceConnection : BaseDeviceConnection`

Device connection implementation for Limitless Pendant devices
Uses protobuf-like message encoding with fragment reassembly
Supports both batch mode (stored recordings) and real-time streaming
Ported from: omi/app/lib/services/devices/limitless_connection.dart

### `parseFlashPageInfo(_ flashPageData: [UInt8])`

### `extractOpusFramesFromFlashPage(_ flashPageData: [UInt8])`

### `parseBlePacket(_ data: [UInt8])`

### `getStorageStatus()`

Get storage status

### `getFlashPageCount()`

Get flash page count

### `enableBatchMode()`

Enable batch mode to download stored flash pages

### `disableBatchMode()`

Disable batch mode

### `acknowledgeProcessedData(_ upToIndex: Int)`

Acknowledge processed data

### `unpairWithoutReset()`

Unpair without reset

## struct `BlePacket`

## extension `Date`
