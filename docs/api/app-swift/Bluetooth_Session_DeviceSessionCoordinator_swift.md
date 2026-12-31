# `DeviceSessionCoordinator.swift`

<small>`Bluetooth/Session/DeviceSessionCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Session/DeviceSessionCoordinator.swift)</small>

## enum `DeviceSessionPhase : Equatable, Sendable`

## struct `DeviceSessionSnapshot : Equatable`

## struct `DeviceReconnectRequest`

## enum `DeviceSessionCoordinatorError : LocalizedError, Equatable`

## protocol `DeviceSessionScheduledAction : AnyObject`

### `cancel()`

## protocol `DeviceSessionScheduling : AnyObject`

## class `DeviceSessionTaskScheduler : DeviceSessionScheduling`

### `cancel()`

## class `DeviceSessionCoordinator : DeviceConnectionDelegate`

### `connect(to device: BtDevice)`

### `reconnect(_ request: DeviceReconnectRequest)`

### `disconnect(reconnectAfter delay: Duration? = .zero)`

### `unpair()`

### `startReconnecting()`

### `stopReconnecting()`

### `isReady(generation: UInt64)`
