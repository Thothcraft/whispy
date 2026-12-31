# `RewindModels.swift`

<small>`Rewind/Core/RewindModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindModels.swift)</small>

## struct `Screenshot : Codable, FetchableRecord, MutablePersistableRecord, Identifiable, Equatable`

Represents a captured screenshot stored in the Rewind database

**`MutablePersistableRecord`, deliberately.** `didInsert` is how this row learns the rowid
SQLite generated for it, and capture keys everything that follows the insert — embeddings,
canonical-memory linkage — to that id. `PersistableRecord` declares `didInsert` non-mutating
and ships an empty default, so a `mutating func didInsert` on a `PersistableRecord` struct is
not a witness for it: it compiles, never runs, and every insert quietly returns `id == nil`.

### `matchingBlocks(for query: String)`

Get text blocks that match a search query

### `contextSnippet(for query: String)`

Get a context snippet for a search query

## struct `ScreenshotSearchResult : Identifiable, Equatable`

A search result containing a screenshot and match information

## struct `SearchResultGroup : Identifiable, Equatable`

A group of search results from the same app/window context within a time window

## extension `Array where Element == Screenshot`

### `groupedByContext(timeWindowSeconds: TimeInterval = 30)`

Group screenshots by app/window context within a time window
- Parameter timeWindowSeconds: Maximum gap between screenshots to be considered same group
- Returns: Array of grouped results, preserving relevance order

## enum `RewindError : LocalizedError`

## struct `VideoChunkInfo`

Info about a video chunk file for database rebuild

## class `RewindSettings : ObservableObject`

Settings for the Rewind feature

### `isAppExcluded(_ appName: String)`

Check if an app is excluded from screen capture

### `effectiveCaptureInterval(isOnBattery: Bool)`

### `excludeApp(_ appName: String)`

### `includeApp(_ appName: String)`

Remove an app from the exclusion list

### `resetToDefaults()`

Reset excluded apps to defaults

## extension `Screenshot`

Owner-scoped retry journal for context-bucket purge-on-exclude. A global
string-array marker would let account A's failed purge run against account B
after an owner switch; this map keeps retries bound to the originating owner.

## extension `Screenshot : TableDocumented`

## Functions

### `contains(timestamp: Date, within window: TimeInterval)`
