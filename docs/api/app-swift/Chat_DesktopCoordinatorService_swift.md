# `DesktopCoordinatorService.swift`

<small>`Chat/DesktopCoordinatorService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/DesktopCoordinatorService.swift)</small>

## protocol `DesktopCoordinatorRuntimeControlling : Sendable`

## extension `AgentRuntimeProcess : DesktopCoordinatorRuntimeControlling`

## enum `DesktopCoordinatorOriginSurface : String, CaseIterable, Sendable`

## struct `DesktopCoordinatorAwarenessSnapshot : Codable`

## struct `DesktopCoordinatorAutomationProjection : Codable`

## struct `DesktopCoordinatorSessionProjection : Codable`

## struct `DesktopCoordinatorActionQueueItem : Codable`

## struct `DesktopCoordinatorOpenLoops : Codable`

## enum `DesktopCoordinatorIntentProposal : Equatable`

## struct `DesktopCoordinatorIntentSyntaxFacts : Equatable`

## struct `DesktopCoordinatorRouteDecision : Equatable`

## struct `DesktopCoordinatorDispatchProjection : Codable`

## struct `DesktopCoordinatorCompletionDeltaItem : Codable`

## struct `DesktopCoordinatorCompletionDelta : Codable`

## struct `DesktopCoordinatorSpawnedAgent : Codable`

## struct `DesktopCoordinatorSpawnBatch : Codable`

## struct `DesktopCoordinatorProducerJournalDescriptor : Sendable`

## struct `DesktopCoordinatorAgentRunInspection : Codable`

## class `DesktopCoordinatorService`

### `awarenessSnapshot()`

### `awarenessSnapshotJSON(limit: Int = 50)`

### `actionQueueJSON(limit: Int = 50)`

### `openLoopsJSON(limit: Int = 50)`

### `resolveDispatchJSON(dispatchId: String, resolution: String)`

### `actionQueue()`

### `openLoops()`

### `inspectRun(runId: String)`

### `cancelAgentRun(runId: String, reason: String = "Stopped by user")`

### `dismissFloatingRunAttention(runId: String, reason: String = "Dismissed by user")`

### `inspectAgentRun(runId: String)`

### `inspectArtifactsForRun(runId: String)`

### `peekCompletedAgentDelta(surfaceKind: String, limit: Int = 5)`

### `acknowledgeCompletedAgentDelta(surfaceKind: String, ids: [String])`

### `runtimeControlManifest()`

### `listFloatingAgentPills(limit: Int = 50)`

### `floatingAgentStatusSummary(limit: Int = 8)`

## extension `DesktopCoordinatorAutomationProjection`

## extension `Encodable`

### `desktopCoordinatorJSONString()`
