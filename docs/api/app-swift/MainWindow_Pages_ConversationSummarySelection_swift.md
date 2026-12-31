# `ConversationSummarySelection.swift`

<small>`MainWindow/Pages/ConversationSummarySelection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/ConversationSummarySelection.swift)</small>

## enum `ConversationSummarySelection`

Pure selection and composition policy for a conversation summary.

The backend keeps a compatibility `overview` alongside structured headed sections. In some
generations the overview is the deterministic Markdown projection of those sections; mounting
both values is therefore a duplicate summary. This policy chooses exactly one canonical body and
carries its provenance separately from the optional app id (legacy app results can be unattributed).

### `presentable(_ text: String)`

## enum `Kind : String, Equatable`

## struct `Primary : Equatable`

The one body every summary surface should render, together with its explicit source identity.

### `appDisplayName(resolvedName: String?)`

## struct `Secondary : Identifiable`
