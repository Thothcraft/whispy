# `ChatFirstCapabilityProjection.swift`

<small>`Chat/ChatFirstCapabilityProjection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatFirstCapabilityProjection.swift)</small>

## struct `ChatFirstCapabilityProjection : Equatable, Sendable`

Immutable process-local projection of server-owned workflow control.
The Chat-first shell samples this before resolving Main Chat; no local data or
preference may reconstruct it, and absence means capability-off.
