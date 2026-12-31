# `RealtimeHubSessionTypes.swift`

<small>`FloatingControlBar/RealtimeHubSessionTypes.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubSessionTypes.swift)</small>

## struct `SessionCallbackBox <T>: @unchecked Sendable`

## enum `RealtimePostToolContinuationStartResult : Equatable`

## protocol `RealtimeHubSessionDelegate : AnyObject`

### `hubDidConnect(source: RealtimeHubSession)`

### `hubDidFinishTurn(identity: RealtimeHubEventIdentity?, source: RealtimeHubSession)`

### `hubDidError(_ failure: RealtimeHubTransportFailure, source: RealtimeHubSession)`

### `hubDidOpenInputWindow(source: RealtimeHubSession)`

The session became able to accept injected (non-PTT) context — a warm
Gemini activity window just opened. The capability signal that retries a
background-agent completion left unadvanced while the session was idle.

## extension `RealtimeHubSessionDelegate`

### `hubDidOpenInputWindow(source: RealtimeHubSession)`

Default no-op: only the controller that owns background-completion delivery
needs the "ready for injected context" signal.

## enum `RealtimeHubTransportFailureKind : String, Equatable, Sendable`

## struct `RealtimeHubTransportFailure : Equatable, Sendable`

## struct `RealtimeHubEventIdentity : Equatable, Sendable`

## enum `GeminiRealtimeEventOwnership`
