# `ConversationRepository.swift`

<small>`MainWindow/Conversations/ConversationRepository.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Conversations/ConversationRepository.swift)</small>

## class `ConversationCacheWriteScope : @unchecked Sendable`

Synchronous session fence for conversation cache transaction admission.

A reset advances the generation immediately, so no later write from the
previous account can enter SQLite. A write already admitted keeps using the
per-user database pool it captured before reset; the lock is never held over
database work, so sign-out cannot stall the main actor behind a large write.

### `capture()`

### `advance()`

### `ensureCurrent(_ expected: Int)`

### `isCurrent(_ expected: Int)`

## struct `ConversationListQuery : Equatable`

## enum `ConversationSnapshotSource : Equatable`

## enum `ConversationRestoreError : LocalizedError`

## struct `ConversationRepositorySnapshot : Equatable`

## protocol `ConversationRemoteDataSource : Sendable`

### `list(query: ConversationListQuery, offset: Int, limit: Int)`

### `count(query: ConversationListQuery)`

### `detail(id: String)`

### `search(text: String, includeDiscarded: Bool)`

### `restore(id: String)`

### `setStarred(id: String, starred: Bool)`

### `updateTitle(id: String, title: String)`

### `moveToFolder(id: String, folderId: String?)`

## protocol `ConversationLocalDataSource : Sendable`

### `list(query: ConversationListQuery)`

### `count(query: ConversationListQuery)`

### `detail(id: String)`

## extension `ConversationLocalDataSource`

## struct `LiveConversationRemoteDataSource : ConversationRemoteDataSource`

### `list(query: ConversationListQuery, offset: Int, limit: Int)`

### `count(query: ConversationListQuery)`

### `detail(id: String)`

### `search(text: String, includeDiscarded: Bool)`

### `restore(id: String)`

### `setStarred(id: String, starred: Bool)`

### `updateTitle(id: String, title: String)`

### `moveToFolder(id: String, folderId: String?)`

## struct `LiveConversationLocalDataSource : ConversationLocalDataSource`

### `list(query: ConversationListQuery)`

### `count(query: ConversationListQuery)`

### `detail(id: String)`

## class `ConversationRepository`

### `stage(in mutation: inout ConversationPendingMutation)`

### `clearIfCurrent(in mutation: inout ConversationPendingMutation)`

### `rollback(_ conversation: ServerConversation, to baseline: ServerConversation)`

### `load(query: ConversationListQuery, includeCache: Bool = true)`

### `refresh(query: ConversationListQuery)`

### `loadMore()`

Fetch the next server page without discarding conversations already visible.
The backend owns each returned row; the existing page order remains stable.

### `search(text: String, includeDiscarded: Bool = false)`

### `cancelSearch()`

### `detail(id: String)`

A detail known only by id — another device's recording of an event, which
the loaded list may not hold. Same cache-then-revalidate path, but with no
seed to fall back on a failed fetch with nothing cached throws.

### `setStarred(id: String, starred: Bool)`

### `updateTitle(id: String, title: String)`

### `restore(id: String)`

Restore through the server's explicit keep path. Only publish/cache a
successful canonical response, fenced to the account that requested it.

### `replace(_ conversation: ServerConversation)`

Replace a conversation in local state with a freshly-fetched server
version. Used after reprocess so the row sees the new `status` and full
`structured` payload (not just title), which matters when reprocess
restarts processing or completes. Unlike ordinary detail reads, this response
acknowledges recovery even when it omits the list-only `home_step` field.

### `moveToFolder(id: String, folderId: String?)`

### `remove(id: String)`

### `reset()`
