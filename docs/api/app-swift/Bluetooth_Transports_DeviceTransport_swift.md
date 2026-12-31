# `DeviceTransport.swift`

<small>`Bluetooth/Transports/DeviceTransport.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Transports/DeviceTransport.swift)</small>

## enum `DeviceTransportState : String, Sendable`

Transport layer state for device communication
Ported from: omi/app/lib/services/devices/transports/device_transport.dart

## protocol `DeviceTransport : AnyObject`

### `connect()`

Connect to the device

### `disconnect()`

Disconnect from the device

### `isConnected()`

Check if the device is currently connected

### `ping()`

Ping the device to verify connection is alive

### `dispose()`

Clean up resources

## extension `DeviceTransport`

## enum `DeviceTransportError : LocalizedError`
