# `AppState+DataLoading.swift`

<small>`AppState/AppState+DataLoading.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+DataLoading.swift)</small>

## extension `AppState`

### `loadConversations()`

Cache-first load owned by ConversationRepository. The repository emits
the cached projection immediately and quietly replaces it with server truth.

### `refreshConversations()`

Server-only revalidation for activation and Cmd+R.

### `loadMoreConversations()`

### `setConversationStarred(_ conversationId: String, starred: Bool)`

Optimistically update star state, then settle from the canonical mutation response.

### `toggleStarredFilter()`

Toggle starred filter and reload conversations

### `setDateFilter(_ date: Date?)`

Set date filter and reload conversations

### `clearFilters()`

Clear all filters and reload conversations

### `toggleDiscardedConversations()`

### `restoreConversation(_ id: String)`

### `setFolderFilter(_ folderId: String?)`

Set folder filter and reload conversations

### `loadFolders(fetch: (() async throws -> [Folder])? = nil)`

Load folders from API. `fetch` is a test seam (production uses APIClient).

### `createFolder(name: String, description: String? = nil, color: String? = nil)`

Create a new folder

### `deleteFolder(_ folderId: String, moveToFolderId: String? = nil)`

Delete a folder

### `updateFolder(_ folderId: String, name: String?, description: String?, color: String?)`

Update a folder

### `moveConversationToFolder(_ conversationId: String, folderId: String?)`

Move a conversation through the single conversation repository.

### `updateConversationTitle(_ conversationId: String, title: String)`

Optimistically update title, then settle from the canonical mutation response.

### `replaceConversation(_ refreshed: ServerConversation)`

Replace a conversation in local state with a freshly-fetched server
version. Used after reprocess so the row sees the new `status` and full
`structured` payload (not just title), which matters when reprocess
transitions a `.failed` conversation back to `.completed`.

### `loadConversation(id: String)`

Loads a conversation by id through the repository, for callers that hold
only an id (a capture-group member the list has not loaded). Nil on failure.

### `searchConversations(_ query: String)`

### `cancelConversationSearch()`

### `deleteConversation(_ conversationId: String)`

### `separateConversationFromCaptureGroup(_ conversationId: String)`

Splits a recording out of the event it was grouped into, then refetches so
every member's membership reflects the server.

### `fetchPeople(fetch: (() async throws -> [Person])? = nil)`

Fetches all people from the OMI API. `fetch` is a test seam.

### `createPerson(name: String)`

Creates a new person and adds to local cache

### `assignLiveSpeaker(speakerId: Int, personId: String)`

## enum `SpeakerAssignmentFallbackPolicy`

Assigns segments to a person or user via bulk API
When a backend bulk-assign fails, only "the conversation does not exist
there yet" may fall back to a local-first assignment — any other failure
(auth, validation, server error) must surface to the user, because the
backend HAS the conversation and rejected the change.

## enum `SpeakerAssignmentTargets`

The wire targets a caller may send: backend segment ids, or `#index:N`
positional fallbacks for segments stored without ids (the same contract
the backend's `_resolve_bulk_segment_indices` accepts). The local half of
an assignment must resolve BOTH — matching only ids silently drops every
positional target on the floor.

## enum `LiveSpeakerAssignment`

## struct `Context`
