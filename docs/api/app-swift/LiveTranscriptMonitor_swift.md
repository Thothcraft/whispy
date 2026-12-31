# `LiveTranscriptMonitor.swift`

<small>`LiveTranscriptMonitor.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LiveTranscriptMonitor.swift)</small>

## class `LiveTranscriptMonitor : ObservableObject`

### `updateSegments(_ newSegments: [SpeakerSegment])`

Update segments - called from transcription service

### `clear()`

Clear live segments, automatically snapshotting them to savedSegments

### `clearSaved()`

Clear the saved snapshot (e.g. when user collapses the transcript panel)
