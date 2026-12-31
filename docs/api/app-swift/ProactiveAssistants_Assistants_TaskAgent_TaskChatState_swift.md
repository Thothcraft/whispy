# `TaskChatState.swift`

<small>`ProactiveAssistants/Assistants/TaskAgent/TaskChatState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskAgent/TaskChatState.swift)</small>

## struct `TaskChatOwnerLease : Equatable, Sendable`

## struct `TaskChatProviderRecovery : Equatable, Sendable`

Historical recovery is display state only. It never grants producing-turn
authority or rewrites the failed turn when a thread is reopened.

## enum `TaskChatTerminalDisposition : Equatable`

## struct `TaskChatProducingRunProjection : Equatable`

Exact run/attempt linkage for the one assistant turn admitted by the active
task-chat query. Runtime status is indexed by surface for display, but a
terminal projection may request a canonical refresh only through this
narrower producing-turn identity; it never writes journal state itself.

### `terminalMessageID(for projection: AgentRunProjection)`

## class `TaskChatState : ObservableObject`

### `selectTask(_ taskId: String)`

### `invalidateOwnerState()`

Synchronous account boundary. The coordinator calls this from the
MainActor owner-change notification before new-owner work is admitted.
Every suspended callback retains the previous generation and becomes a
no-op even if its bridge continuation resumes later.

### `loadPersistedMessages()`

### `useOmiAI()`

### `surfaceRuntimeFailure(_ projection: AgentRunProjection, fallbackMessage: String? = nil)`

### `stopAgent()`
