# `AgentRuntimeBridgeLifecycle.swift`

<small>`Chat/AgentRuntimeBridgeLifecycle.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentRuntimeBridgeLifecycle.swift)</small>

## struct `AgentRuntimeBridgeLifecycle : Equatable, Sendable`

Pure lifecycle policy for the local JSONL bridge. Process/pipe I/O stays in
`AgentRuntimeProcess`; this type owns only legal state transitions and the
replay safety facts that must survive a crash/restart sequence.

A bridge-start failure is terminal for the attempted launch, but is
deliberately recoverable: the caller can request a restart and surface a
retry action instead of leaving chat in an ambiguous non-running state.

## enum `State : String, CaseIterable, Sendable`

## enum `StartFailure : String, Equatable, Sendable`

## enum `Event : Equatable, Sendable`

## enum `Effect : Equatable, Sendable`
