# `AgentArtifactProjection.swift`

<small>`Chat/AgentArtifactProjection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentArtifactProjection.swift)</small>

## struct `AgentArtifactProjection : Codable, Equatable, Identifiable`

## struct `AgentArtifactProjectionRequest : Equatable`

## enum `AgentArtifactProjectionError : LocalizedError, Equatable`

## protocol `AgentArtifactProjectionLoading : Sendable`

### `controlTool(name: String, input: RuntimeJSONPayloadBox)`

## extension `AgentBridge : AgentArtifactProjectionLoading`

### `controlTool(name: String, input: RuntimeJSONPayloadBox)`

## class `AgentArtifactProjectionStore : ObservableObject`

### `load(request: AgentArtifactProjectionRequest, bridge: AgentArtifactProjectionLoading)`
