# `CaptureArchiveRepository.swift`

<small>`MainWindow/ChatFirst/CaptureArchiveRepository.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/CaptureArchiveRepository.swift)</small>

## enum `CaptureConversationFocusRoutingPolicy`

Adapts an Omi-capture deep link to the canonical Conversations detail.
The capture repository resolves provenance; this policy keeps focus
acknowledgement tied to the exact record and playback preparation.

## struct `CaptureArchiveQuery : Equatable, Sendable`

The capture archive has a single, non-negotiable provenance query. It is
intentionally separate from `ConversationListQuery`, whose legacy callers
may display mixed desktop, phone, and hardware conversations.

## extension `ServerConversation`

## protocol `CaptureArchiveRemoteDataSource : Sendable`

### `list(query: CaptureArchiveQuery)`

### `count(query: CaptureArchiveQuery)`

### `detail(id: String)`

## protocol `CaptureArchiveLocalDataSource : Sendable`

### `list(query: CaptureArchiveQuery)`

### `count(query: CaptureArchiveQuery)`

### `detail(id: String)`

### `store(_ conversation: ServerConversation)`

## struct `LiveCaptureArchiveRemoteDataSource : CaptureArchiveRemoteDataSource`

### `list(query: CaptureArchiveQuery)`

### `count(query: CaptureArchiveQuery)`

### `detail(id: String)`

## struct `LiveCaptureArchiveLocalDataSource : CaptureArchiveLocalDataSource`

### `list(query: CaptureArchiveQuery)`

### `count(query: CaptureArchiveQuery)`

### `detail(id: String)`

### `store(_ conversation: ServerConversation)`

## class `CaptureArchiveRepository : ObservableObject`

### `loadInitial(force: Bool = false)`

### `refresh()`

### `loadNextPage()`

### `select(_ capture: ServerConversation)`

### `clearSelection()`

Selection is the archive's only detail-presentation state. Clearing it
also fences any detail request that was still resolving for the old row.

### `loadDetail(id: String)`

Detail always revalidates from the source-scoped list's selected capture.
It never falls back to a generic list request if the detail read fails.
