# `AgentLifecycleTranscriptProjection.swift`

<small>`Chat/AgentLifecycleTranscriptProjection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentLifecycleTranscriptProjection.swift)</small>

## enum `AgentLifecycleTranscriptProjection`

Produces a presentation-only transcript for agent lifecycle receipts.

The kernel's session, run, and pill identifiers remain in structured blocks
for lifecycle linking and recovery. They are implementation details, though,
so they must not also leak through an assistant's free-form launch prose.
