# `AgentRuntimeStatusStore.swift`

<small>`Chat/AgentRuntimeStatusStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentRuntimeStatusStore.swift)</small>

## struct `AgentSurfaceReference : Hashable, Sendable`

### `realtimeVoiceCompanion()`

Keeps PTT on the same external chat identity as the visible main chat while
preserving its own realtime renderer and tool surface. The kernel uses the
external reference to bind the shared canonical conversation.

## enum `AgentClientScope`

## enum `AgentRunProjectionStatus : String, Sendable`

## struct `AgentRunProjection : Identifiable, Sendable`

## class `AgentRuntimeStatusStore : ObservableObject`

### `reset()`

### `projection(for surface: AgentSurfaceReference)`

### `clear(surface: AgentSurfaceReference)`

### `beginRequest(surface: AgentSurfaceReference, statusText: String? = "Starting…")`

### `updateActivity(surface: AgentSurfaceReference, statusText: String?)`

### `recordLocalFailure(surface: AgentSurfaceReference, error: String)`

### `recordLocalCancellation(surface: AgentSurfaceReference, message: String? = nil)`

### `ingest(message: AgentRuntimeProcess.RuntimeMessage, surface: AgentSurfaceReference)`

### `taskProjections(limit: Int = 20)`

### `floatingPillProjections(limit: Int = 20)`

### `floatingPillProjection(pillId: UUID)`
