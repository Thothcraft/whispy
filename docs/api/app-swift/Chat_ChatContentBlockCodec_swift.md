# `ChatContentBlockCodec.swift`

<small>`Chat/ChatContentBlockCodec.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatContentBlockCodec.swift)</small>

## enum `ChatContentBlockCodec`

Shared encode/decode for structured chat content blocks.
Used by task-chat local SQLite and main-chat `saveMessage` metadata so
`agentSpawn` / `agentCompletion` survive reload (INV-6 rule 4).

## enum `ChatJSONScalar`

## extension `ChatContentBlock : Equatable`

Field-by-field equality. Hand-written because `questionCard.options` is
`[[String: Any]]`, which cannot synthesize conformance. This exists for
`ChatBubbleIdentity`: SwiftUI diffs every bubble on every transcript pass,
so identity comparison must compare fields — the previous
`ChatContentBlockCodec.comparisonData` term re-encoded both sides of every
unchanged row (a JSON serialization pair per bubble per pass).
