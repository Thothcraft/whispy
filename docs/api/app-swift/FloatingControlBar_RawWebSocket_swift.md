# `RawWebSocket.swift`

<small>`FloatingControlBar/RawWebSocket.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RawWebSocket.swift)</small>

## enum `RealtimeRawWebSocketFailurePhase : String, Sendable`

## struct `RealtimeRawWebSocketFailure : @unchecked Sendable`

## protocol `RealtimeRawWebSocketTransport : AnyObject`

### `connect()`

### `sendText(_ text: String, completion: (@Sendable (Error?) -> Void)?)`

### `close()`

### `closeAndWait()`

## class `RawWebSocket : RealtimeRawWebSocketTransport, @unchecked Sendable`

### `connect()`

### `sendText(_ text: String, completion: (@Sendable (Error?) -> Void)? = nil)`

### `close()`

### `closeAndWait()`
