# `ProcessingConversationWatcher.swift`

<small>`ProcessingConversationWatcher.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProcessingConversationWatcher.swift)</small>

## class `ProcessingConversationWatcher : ObservableObject`

### `isSettlingDerived(_ conversationID: String)`

### `sync(with conversations: [ServerConversation])`

Reconcile with the currently visible list: start following new
processing rows, stop following rows that left the list or resolved
through another path (a `memory_created` refresh, a reprocess).

### `stopAll()`
