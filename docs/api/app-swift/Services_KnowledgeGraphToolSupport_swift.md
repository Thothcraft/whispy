# `KnowledgeGraphToolSupport.swift`

<small>`Services/KnowledgeGraphToolSupport.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/KnowledgeGraphToolSupport.swift)</small>

## enum `KnowledgeGraphToolSupport`

## struct `ClientGraph : Sendable`

Release-lane contract: this type crosses the async seam out of `resolveDiscoveryText`, so it
must stay `Sendable`: the whole-module release compile (the auto-release gate) rejects a
non-Sendable return here even when debug builds stay quiet. See #11373/#11374.

## struct `Node : Sendable`

## struct `Edge : Sendable`

## enum `ResolveOutcome : Sendable`
