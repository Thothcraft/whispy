# `ChatErrorState.swift`

<small>`Chat/ChatErrorState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatErrorState.swift)</small>

## enum `BridgeUnavailableReason : Equatable, Sendable`

Why the bridge process is unavailable. Used to drive copy and choose
whether the primary recovery opens runtime install docs or retries.

## enum `ChatErrorState : Equatable, Sendable`

The five recoverable error states the chat UI renders inline.

Anything that does NOT map to a case here (e.g. `BridgeError.encodingError`,
`.quotaExceeded`, opaque `.agentError`) is intentionally left to the existing
`errorMessage` banner / sheets. The `from(_:)` factory returns `nil` in
those cases so callers can fall through.

## enum `ChatErrorRecoveryAction : Equatable, Sendable, CaseIterable`

One primary recovery action per error card. Multiple cases may share the
same recovery — that's intentional.

## extension `ChatErrorState`

## extension `ChatErrorState`
