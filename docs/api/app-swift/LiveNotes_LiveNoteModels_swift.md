# `LiveNoteModels.swift`

<small>`LiveNotes/LiveNoteModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LiveNotes/LiveNoteModels.swift)</small>

## struct `LiveNote : Identifiable, Equatable, Sendable`

A note generated during a live recording session

## struct `LiveNoteRecord : Codable, FetchableRecord, PersistableRecord, Identifiable`

Database record for live notes
Stores AI-generated or manual notes during recording sessions

### `toLiveNote()`

Convert to LiveNote for UI consumption

## extension `LiveNoteRecord : TableDocumented`

## enum `LiveNoteError : LocalizedError`

Errors for LiveNote operations
