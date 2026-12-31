# `LiveNotesMonitor.swift`

<small>`LiveNotes/LiveNotesMonitor.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LiveNotes/LiveNotesMonitor.swift)</small>

## protocol `LiveNoteGenerating : Sendable`

### `generateNote(prompt: String, systemPrompt: String)`

## extension `GeminiClient : LiveNoteGenerating`

### `generateNote(prompt: String, systemPrompt: String)`

## protocol `LiveNoteStoring : Sendable`

### `updateNote(id: Int64, text: String)`

### `deleteNote(id: Int64)`

### `getLiveNotes(sessionId: Int64)`

## extension `NoteStorage : LiveNoteStoring`

## class `LiveNotesMonitor : ObservableObject`

### `startSession(sessionId: Int64)`

Start a new notes session

### `endSession()`

End the current notes session

### `clear()`

Clear all notes (used when recording stops)

### `addManualNote(text: String)`

Add a manual note

### `updateNote(id: Int64, text: String)`

Update an existing note

### `deleteNote(id: Int64)`

Delete a note

### `handleSegmentsUpdate(_ segments: [SpeakerSegment])`

Handle transcript segments update

### `getNotesForCurrentSession()`

Get notes for current session
