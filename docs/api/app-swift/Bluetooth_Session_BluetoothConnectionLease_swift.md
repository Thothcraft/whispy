# `BluetoothConnectionLease.swift`

<small>`Bluetooth/Session/BluetoothConnectionLease.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Session/BluetoothConnectionLease.swift)</small>

## struct `BluetoothConnectionLease : Equatable, Hashable, Sendable`

Manager-owned identity for one CoreBluetooth connection attempt.

CoreBluetooth delegate callbacks carry only a peripheral. The manager keeps
a lease active until a terminal delegate callback (or central reset), so a
later session cannot reuse that peripheral identity while an old callback is
still possible.

## enum `BluetoothConnectionLeaseError : LocalizedError, Equatable`

## protocol `BluetoothCentralConnectionControlling : AnyObject`

## class `BluetoothConnectionLeaseRegistry`

### `requestCancellation(_ lease: BluetoothConnectionLease)`

### `finish(peripheralID: UUID)`

### `reset()`

### `activeLease(for peripheralID: UUID)`
