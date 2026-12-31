# `ConversationDeleteOutcome.swift`

<small>`MainWindow/Conversations/ConversationDeleteOutcome.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Conversations/ConversationDeleteOutcome.swift)</small>

## enum `ConversationDeleteOutcome : Equatable, Sendable`

A delete only removes the local row once the server confirms absence.

## class `ConversationDeleteFeedback : ObservableObject`

### `present(_ outcome: ConversationDeleteOutcome)`

## extension `View`

### `conversationDeleteFeedback(_ feedback: ConversationDeleteFeedback, retry: @escaping () -> Void)`

## Functions

### `body(content: Content)`
