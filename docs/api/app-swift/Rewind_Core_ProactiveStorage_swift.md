# `ProactiveStorage.swift`

<small>`Rewind/Core/ProactiveStorage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/ProactiveStorage.swift)</small>

## actor `ProactiveStorage`

Unified storage manager for all proactive assistant data (memories, tasks, advice, focus sessions)
Uses SQLite for local persistence with backend sync

### `invalidateCache()`

Invalidate cached DB queue (called on user switch / sign-out)

### `insertExtraction(_ extraction: ProactiveExtractionRecord)`

### `getExtraction(id: Int64)`

Get extraction by ID

### `getExtractionWithScreenshot(id: Int64)`

Get extraction with its screenshot

### `updateExtraction(id: Int64, updates: ExtractionUpdate)`

Update extraction

### `markExtractionAsRead(id: Int64)`

Mark extraction as read

### `markAllExtractionsAsRead(type: ExtractionType)`

Mark all extractions of a type as read

### `dismissExtraction(id: Int64)`

Dismiss extraction (hide from list)

### `deleteExtraction(id: Int64)`

Delete extraction

### `getUnsyncedExtractions(type: ExtractionType? = nil)`

Get unsynced extractions

### `getUnreadCount(type: ExtractionType)`

Get unread count for a type

### `searchExtractions(query: String, type: ExtractionType? = nil, limit: Int = 50)`

Search extractions by content

### `getTotalFocusSessionCount()`

Count leftover `focus_sessions` rows for Settings. macOS no longer writes
this table; the query stays so any historical rows remain visible.

### `insertDedupLogRecord(_ record: TaskDedupLogRecord)`

### `getDedupLogRecords(limit: Int = 100, offset: Int = 0)`

Get dedup log records for review

### `deleteExtractionsOlderThan(_ date: Date)`

Delete old extractions (for data retention)

## struct `ExtractionUpdate`

Update parameters for extractions

## enum `ProactiveStorageError : LocalizedError`

Errors for ProactiveStorage operations
