# `AgentPill.swift`

<small>`FloatingControlBar/AgentPill.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/AgentPill.swift)</small>

## class `AgentPill : ObservableObject, Identifiable`

### `applyCanonicalProviderIdentity(_ rawValue: String?)`

Provider provenance is kernel-authored and may arrive after the local
projection is created (snapshot hydration/restart). It is display truth,
never execution authority; `bridgeHarnessOverride` remains the immutable
launch request for locally-created pills.

### `markContentChanged()`

## enum `Status : Equatable`

## enum `AgentOwnerBoundSpawnResult <Value: Sendable>: Sendable`

## struct `AgentPillProducerJournalIntent : Sendable`

Singleton that owns visible `AgentPill` projections. It never owns agent
execution; spawn/continue/stop delegate to the canonical runtime.

## struct `AgentPillLifecycleConvergencePolicy`

## enum `AgentPillTerminalJournalMaterializationDecision : Equatable`

## struct `AgentPillTerminalJournalMaterializationPolicy`

The runtime session list is status-only. A successful completion is not
journal-ready until the corresponding `get_agent_run` result has supplied
its canonical final output. This small pure policy is intentionally shared
by the materializer and its ordering regression test.

## class `AgentPillsManager : ObservableObject`

### `quiesceProjectionRefreshForTesting()`

Hermetic tests that only exercise in-memory projection state must not
let the singleton's eager refresh start the real shared agent runtime.

### `resetOwnerProjection()`

### `producingJournalSurface(for pillID: UUID)`

### `dismiss(pillID: UUID)`

Force-dismiss a pill.

### `stop(pillID: UUID)`

### `markViewed(pillID: UUID)`

### `replaceWithAutomationPills(count requestedCount: Int)`

### `clearCompleted()`

Remove all completed (done or failed) pills.

### `snapshots(limit: Int = 20)`

### `refreshProjectedPillsFromKernel()`

### `findPill(matching preference: AgentTimelineHydratePreference)`

Package-visible for hermetic preference-matching tests.

### `replacePillsForTesting(_ next: [AgentPill])`

Test hook: replace in-memory pills without kernel I/O.

### `lifecycleConvergenceSnapshot(runIDs: Set<String>)`

Non-production automation reads this cross-surface contract without
returning prompts, completion text, or other raw agent output.

### `snapshotJSON(limit: Int = 20)`

### `statusSummary(limit: Int = 8)`

## enum `DirectedProvider : String, Equatable`

## struct `Snapshot : Encodable`
