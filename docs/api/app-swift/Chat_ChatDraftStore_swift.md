# `ChatDraftStore.swift`

<small>`Chat/ChatDraftStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatDraftStore.swift)</small>

## struct `ChatDraftKey : Hashable, Sendable`

Stable identity for unsent text in one conversational composer.

Drafts are deliberately separate from chat/session persistence: they are local UI
intent and never become conversation history until a send is accepted.

## class `ChatDraftStore`

### `text(for key: ChatDraftKey, ownerID: String? = nil)`

### `setText(_ text: String, for key: ChatDraftKey, ownerID: String? = nil)`

### `clear(_ key: ChatDraftKey, ownerID: String? = nil)`

### `flush()`

Synchronously persists the latest in-memory values. Used for orderly app
termination and tests; normal edits remain off the main thread.

### `clearAll(ownerID: String?)`

Explicit sign-out is destructive for that account's drafts. Light auth
invalidation intentionally does not call this, so reauthentication retains text.
