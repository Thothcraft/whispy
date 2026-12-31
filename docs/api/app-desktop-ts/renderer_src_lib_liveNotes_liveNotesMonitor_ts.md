# `liveNotesMonitor.ts`

<small>`renderer/src/lib/liveNotes/liveNotesMonitor.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/liveNotes/liveNotesMonitor.ts)</small>

## interface `LiveNoteStorage`

## interface `LiveTranscriptSource`

Minimal read/subscribe surface of the live transcript store (injectable).

## class `LiveNotesMonitor`

### `setGeneratorForTest(gen: LiveNoteGenerator)`

### `getNotes()`

### `isGenerating()`

### `isAiEnabled()`

### `subscribe(cb: () => void)`

### `start()`

### `addManualNote(text: string)`

### `updateNote(id: string, text: string)`

Edit a note's text (explicit user action). Reseeds accumulator context.

### `deleteNote(id: string)`

Delete a note (explicit user action). Reseeds accumulator context.

### `setAiEnabled(enabled: boolean)`

## Functions

### `newId()`

### `toAccumulatorSegments(segments: TranscriptLine[])`
