# `ConversationReconciliationPolicy.swift`

<small>`ConversationReconciliationPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ConversationReconciliationPolicy.swift)</small>

## struct `ConversationPendingMutation : Equatable`

Local user edits that have succeeded locally/API-side but may not be reflected
in the next eventually-consistent server list response yet.

The reconciliation layer treats these as short-lived overlays. Everything
else in the server list remains authoritative over cache data.

Each field carries its own `recordedAt` so that a later star or folder change
does not accidentally refresh the TTL of an older title overlay (and vice-versa).

## struct `ConversationReconciliationResult : Equatable`

## enum `ConversationReconciliationPolicy`
