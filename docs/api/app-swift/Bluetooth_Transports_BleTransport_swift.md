# `BleTransport.swift`

<small>`Bluetooth/Transports/BleTransport.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Transports/BleTransport.swift)</small>

## class `BleTransport : NSObject, DeviceTransport`

### `connect()`

### `disconnect()`

### `dispose()`

### `isConnected()`

### `ping()`

### `didDiscoverServices(_ services: [CBService], error: Error?)`

### `didDiscoverCharacteristics(for service: CBService, error: Error?)`

### `didUpdateValue(for characteristic: CBCharacteristic, error: Error?)`

### `didWriteValue(for characteristic: CBCharacteristic, error: Error?)`

## extension `BleTransport : CBPeripheralDelegate`

## Functions

### `makeStream()`

### `yield(_ data: Data)`

### `finish(throwing error: Error? = nil)`
