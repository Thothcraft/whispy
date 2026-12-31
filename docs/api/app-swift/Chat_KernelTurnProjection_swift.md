# `KernelTurnProjection.swift`

<small>`Chat/KernelTurnProjection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/KernelTurnProjection.swift)</small>

## struct `KernelVoiceContextSnapshot : Equatable, Sendable`

## struct `KernelAutomationTurnRange : Equatable, Sendable`

## enum `KernelAgentLifecycleMutation`

## struct `Result`

## class `KernelTurnProjection`

### `attachClient(_ client: AgentClient.Session)`

### `attachControlClient(_ client: AgentClient.Session)`

Attach the owner-bound client for a non-production journal control action
without starting a model session or scheduling projection refresh work.

### `invalidateOwnerState()`

Synchronous owner teardown. Suspended work retains its old epoch and can
neither mutate checkpoints nor project owner A rows after owner B starts.

### `refresh(surface: AgentSurfaceReference)`

### `reload(surface: AgentSurfaceReference)`

### `clearOwnerSurfaceState(chatId: String = "default")`

## struct `ExchangeTurn`
