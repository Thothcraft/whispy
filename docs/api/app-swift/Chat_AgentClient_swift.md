# `AgentClient.swift`

<small>`Chat/AgentClient.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentClient.swift)</small>

## enum `AgentContextAdmissionRetry`

### `admit(_ context: AgentContextFreshness?)`

### `admitRefreshed()`

## enum `AgentClient`

Unified entry point for agent runtime queries. Owns all `AgentBridge` construction.

## struct `QueryResult : Sendable`

### `requireSucceeded()`

## actor `Session`

Long-lived bridge session for main chat and other streaming surfaces.

### `start()`

### `restart()`

### `prepareForCrashRecovery()`

### `stop()`

### `stopAndWaitForExit()`

### `invalidateSurface(_ surface: AgentSurfaceReference)`

### `requestProviderAuth()`

### `warmupSession(_ session: AgentSurfaceSession)`

### `getContextSnapshot(sessionId: String, surfaceKind: String)`

### `testPlaywrightConnection()`

### `interrupt()`

### `bindRealtimeChatLaneInterrupt(_ identity: String)`

### `unbindRealtimeChatLaneInterrupt(_ identity: String)`

### `interruptRealtimeChatLane(identity: String)`
