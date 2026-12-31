# `NoteStorage.swift`

<small>`LiveNotes/NoteStorage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LiveNotes/NoteStorage.swift)</small>

## actor `NoteStorage`

Actor-based storage manager for live notes during recording sessions
Provides crash-safe persistence for notes generated during transcription

### `invalidateCache()`

Invalidate cached DB queue (called on user switch / sign-out)

### `updateNote(id: Int64, text: String)`

Update an existing note's text

### `deleteNote(id: Int64)`

Delete a note

### `getNote(id: Int64)`

Get a note by ID

### `getNotes(sessionId: Int64)`

Get all notes for a session ordered by timestamp

### `getNoteCount(sessionId: Int64)`

Get note count for a session

### `deleteNotesForSession(sessionId: Int64)`

Delete all notes for a session

### `getLiveNotes(sessionId: Int64)`

Get notes as LiveNote structs for UI
