# `BluetoothManager.swift`

<small>`Bluetooth/BluetoothManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/BluetoothManager.swift)</small>

## enum `BluetoothCentralEvent : Equatable, Sendable`

## protocol `DeviceBluetoothManaging : AnyObject`

### `prepareForStateUpdates()`

### `startScanning(timeout: TimeInterval)`

### `stopScanning()`

## class `BluetoothManager : NSObject, ObservableObject`

### `startScanning(timeout: TimeInterval = 5.0)`

Start scanning for supported BLE devices
- Parameter timeout: Scan duration in seconds (default: 5)

### `stopScanning()`

Stop the current scan

### `peripheral(for device: BtDevice)`

Get the CBPeripheral for a discovered device
- Parameter device: The BtDevice to get the peripheral for
- Returns: The CBPeripheral, or nil if not found

### `triggerPermissionPrompt()`

Trigger the Bluetooth permission dialog by attempting to scan
This bypasses the poweredOn guard because we need to trigger the system prompt

## extension `BluetoothManager : DeviceBluetoothManaging, BluetoothCentralConnectionControlling`

### `prepareForStateUpdates()`

## extension `BluetoothManager : CBCentralManagerDelegate`
