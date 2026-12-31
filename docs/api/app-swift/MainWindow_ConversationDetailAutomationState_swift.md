# `ConversationDetailAutomationState.swift`

<small>`MainWindow/ConversationDetailAutomationState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ConversationDetailAutomationState.swift)</small>

## class `ConversationDetailAutomationState : ObservableObject`

### `prepareCitationFocus(conversationId: String, transcriptSegmentIds: [String])`

A user-opened citation uses the same transcript focus path as automation without
publishing a second open request (the caller already owns navigation).

### `takePendingOpenRequest()`

### `syncPresentedDetail(conversationId: String, transcriptDrawerOpen: Bool)`

### `setTranscriptDrawerOpen(_ open: Bool, conversationId: String)`

### `clear(conversationId: String)`

## struct `OpenRequest : Equatable`
