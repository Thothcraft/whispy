# `AgentArtifactRetention.swift`

<small>`Chat/AgentArtifactRetention.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentArtifactRetention.swift)</small>

## enum `AgentArtifactRetention`

Bounded retention for oversized agent control-tool dumps.

The Node runtime writes truncated tool results under
`Application Support/Omi/Artifacts/<bundle>/tool-output` so a later
`read_tool_output` can recover them. Those files were never expired, so
existing installs accumulated months of JSON. User-facing run artifacts
(owner/session/run/attempt copies) are outside this directory and stay.
