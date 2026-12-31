# `MessageMetadata.swift`

<small>`Chat/MessageMetadata.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/MessageMetadata.swift)</small>

## struct `MessageMetadata : Equatable`

Local-only evidence for one completed assistant turn.

Response Context only shows facts this client observed: tools and SQL on
the turn, whether a screenshot was attached, and the kernel snapshot
admitted at send. Token, cache, and cost numbers are not displayed —
the managed chat path defaults missing usage to zero and may estimate
tokens from prompt length.

## struct `SourceOutcome : Equatable, Identifiable`
