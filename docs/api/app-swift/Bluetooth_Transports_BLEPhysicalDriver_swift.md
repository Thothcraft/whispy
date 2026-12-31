# `BLEPhysicalDriver.swift`

<small>`Bluetooth/Transports/BLEPhysicalDriver.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Transports/BLEPhysicalDriver.swift)</small>

## protocol `BLEPhysicalDriving : AnyObject`

### `connect(sessionGeneration: UInt64)`

### `disconnect()`

### `discoverServices(_ serviceUUIDs: [CBUUID]?)`

### `discoverCharacteristics(_ characteristicUUIDs: [CBUUID]?, for service: CBService)`

### `readValue(for characteristic: CBCharacteristic)`

### `setNotifyValue(_ enabled: Bool, for characteristic: CBCharacteristic)`

### `readRSSI()`

## class `CoreBluetoothPhysicalDriver : BLEPhysicalDriving`

### `connect(sessionGeneration: UInt64)`

### `disconnect()`

### `discoverServices(_ serviceUUIDs: [CBUUID]?)`

### `readValue(for characteristic: CBCharacteristic)`

### `setNotifyValue(_ enabled: Bool, for characteristic: CBCharacteristic)`

### `readRSSI()`
