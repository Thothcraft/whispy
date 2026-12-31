# `HomeFailurePlacement.swift`

<small>`MainWindow/Conversations/HomeFailurePlacement.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Conversations/HomeFailurePlacement.swift)</small>

## class `HomeFailurePlacementStore : ObservableObject`

### `reset()`

### `forget(_ id: String)`

### `remember(_ rows: [ServerConversation], for identity: String?)`

Home filters and search can discover failures outside the current page. Preserve their
Activity links without inserting them into the Home repository's list.

### `activity(_ loaded: [ServerConversation])`

### `refresh()`

## enum `ConversationFailurePlacement`
