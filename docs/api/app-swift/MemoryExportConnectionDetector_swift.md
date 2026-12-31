# `MemoryExportConnectionDetector.swift`

<small>`MemoryExportConnectionDetector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MemoryExportConnectionDetector.swift)</small>

## enum `MemoryExportConnectionDetector`

## enum `ConnectionState : Sendable, Equatable`

How a destination's owned config block relates to the current endpoint:
the canonical `/v1/mcp` URL is `connected`; the legacy `/v1/mcp/sse` alias
with the same key is `needsUpdate` (a migration target, not connected).
