# `AppleNotesReaderService.swift`

<small>`AppleNotesReaderService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppleNotesReaderService.swift)</small>

## struct `AppleNoteRecord : Identifiable, Sendable`

## enum `AppleNotesReaderError : LocalizedError`

## enum `AppleNotesConnectionStatus : Equatable`

## enum `AppleNotesReadOutcome : Equatable`

## enum `AppleNotesReadProbe`

## actor `AppleNotesReaderService`

### `validateSelectedFolder(path: String, remember: Bool = true)`

### `synthesizeFromNotes(notes: [AppleNoteRecord])`

The prompt and the model live in the backend behind POST /v1/connectors/synthesize;
this only formats the note rows and persists what comes back.

### `saveAsMemories(notes: [AppleNoteRecord], limit: Int? = nil) async -> (saved: Int, failed: Int)`

### `rememberSelectedFolder(path: String)`
