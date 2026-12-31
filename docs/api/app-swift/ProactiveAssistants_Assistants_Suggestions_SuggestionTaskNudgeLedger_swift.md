# `SuggestionTaskNudgeLedger.swift`

<small>`ProactiveAssistants/Assistants/Suggestions/SuggestionTaskNudgeLedger.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/Suggestions/SuggestionTaskNudgeLedger.swift)</small>

## struct `SuggestionCommitment : Sendable, Equatable`

## struct `SuggestionTaskNudgeRecord : Codable, Equatable, Sendable`

## struct `SuggestionTaskNudgeLedger : Codable, Equatable, Sendable`

## protocol `SuggestionTaskNudgeLedgerPersisting : AnyObject`

### `load()`

### `save(_ ledger: SuggestionTaskNudgeLedger)`

## class `SuggestionTaskNudgeLedgerDefaults : SuggestionTaskNudgeLedgerPersisting`

### `load()`

### `save(_ ledger: SuggestionTaskNudgeLedger)`

## enum `SuggestionTaskNudgePolicy`

## enum `SuggestionTaskNudgeEngagement`

Engagement (thumbs-down, dismiss, reply) suppresses the named task for 7 days.
