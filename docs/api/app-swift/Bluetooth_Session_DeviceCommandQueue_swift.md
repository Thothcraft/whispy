# `DeviceCommandQueue.swift`

<small>`Bluetooth/Session/DeviceCommandQueue.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Session/DeviceCommandQueue.swift)</small>

## enum `DeviceCommandQueueError : LocalizedError, Equatable`

## class `DeviceCommandQueue`

### `close()`

Permanently closes the one-session queue, cancels active and queued
commands, and joins the tail before adapter brokers are reset.
