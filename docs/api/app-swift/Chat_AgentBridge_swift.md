# `AgentBridge.swift`

<small>`Chat/AgentBridge.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentBridge.swift)</small>

## struct `AgentExecutionProfile : Equatable, Sendable`

## enum `CredentialScope : String, Sendable`

## enum `ExecutionRole : String, Sendable`

## enum `AgentExecutionProfileLifecycle`

## struct `AgentDefaultExecutionProfile : Equatable, Sendable`

## struct `AgentSurfaceSession : Equatable, Sendable`

## struct `LegacyMainChatSessionAliasEntry : Equatable, Hashable, Sendable`

## struct `LegacyMainChatSessionImportReceipt : Equatable, Sendable`

## enum `LegacyMainChatSessionAliasMigration`

## enum `Outcome : Equatable, Sendable`

## struct `AgentSessionCreationProfile : Equatable, Sendable`

## struct `AgentSessionProfileMigration : Equatable, Sendable`

## enum `AgentContextSource : String, CaseIterable, Sendable`

## enum `AgentContextSourceOutcome : String, Sendable`

## struct `AgentContextSourceUpdateReceipt : Equatable, Sendable`

## struct `AgentContextRecentTurn : Equatable, Sendable`

## struct `AgentContextSnapshot : @unchecked Sendable`

### `sourceRevision(for source: AgentContextSource)`

## struct `AgentConversationContextPlan : Equatable, Sendable`

## struct `AgentQueryAttachment : Equatable, Sendable`

## struct `AgentContextFreshness : Equatable, Sendable`

## enum `AgentQueryTerminalStatus : Equatable, Sendable`

## actor `AgentBridge`

Lightweight client handle for the shared Node.js agent runtime.

### `markOutput()`

### `requestProviderAuth()`

### `start()`

### `restart()`

### `prepareForCrashRecovery()`

Reset client registration after an unexpected process exit so `restart()`/`start()`
can spawn a fresh Node bridge (the process is already gone).

### `stopAndWaitForExit()`

### `stop()`

### `invalidateSurface(_ surface: AgentSurfaceReference)`

### `bindRealtimeChatLaneInterrupt(_ identity: String)`

### `unbindRealtimeChatLaneInterrupt(_ identity: String)`

### `testPlaywrightConnection()`

## extension `AgentBridge .QueryResult`

## enum `BridgeError : LocalizedError`
