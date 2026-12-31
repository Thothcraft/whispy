# `DeviceOperationBroker.swift`

<small>`Bluetooth/Session/DeviceOperationBroker.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Session/DeviceOperationBroker.swift)</small>

## enum `DeviceOperationBrokerError : LocalizedError, Equatable, Sendable`

## struct `DeviceOperationHandle <Key: Hashable & Sendable>: Hashable, Sendable`

## enum `DeviceOperationTermination : Equatable, Sendable`

## class `UncorrelatedOperationGate <Key: Hashable & Sendable>`

### `canStart(_ key: Key)`

### `register(_ handle: DeviceOperationHandle<Key>)`

### `takeHandleForCallback(key: Key)`

### `reset()`

## protocol `DeviceOperationClock : Sendable`

### `sleep(for duration: Duration)`

## struct `ContinuousDeviceOperationClock : DeviceOperationClock`

### `sleep(for duration: Duration)`

## actor `DeviceOperationBroker <Key: Hashable & Sendable, Value: Sendable>`

Owns one pending operation per key and guarantees exactly one terminal result.

Device callbacks, timeouts, cancellation, and disconnect can all race. They
converge here so only the first terminal event removes and resumes a pending
continuation; every late event is an explicit no-op.

### `succeed(handle: DeviceOperationHandle<Key>, value: Value)`

### `fail(handle: DeviceOperationHandle<Key>, reason: String)`

### `cancelAll(reason: DeviceOperationBrokerError = .cancelled)`

### `hasPendingOperation(for key: Key)`
