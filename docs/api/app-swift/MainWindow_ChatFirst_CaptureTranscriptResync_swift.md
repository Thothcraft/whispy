# `CaptureTranscriptResync.swift`

<small>`MainWindow/ChatFirst/CaptureTranscriptResync.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/CaptureTranscriptResync.swift)</small>

## protocol `CaptureWordRecognizing : Sendable`

Recognizes words, with times on the audio's clock, from a local audio file.

### `recognizeWords(in audioURL: URL)`

## protocol `CaptureAudioFetching : Sendable`

Fetches a capture's signed audio URL to a local file the recognizer can read.

### `download(_ remoteURL: URL)`

## enum `CaptureTranscriptResyncError : LocalizedError, Equatable`

## actor `ParakeetCaptureWordRecognizer : CaptureWordRecognizing`

On-device recognition with the Parakeet model the app already ships for
live transcription. Models load once per process and stay resident so a
second resync starts immediately.

### `recognizeWords(in audioURL: URL)`

## struct `URLSessionCaptureAudioFetcher : CaptureAudioFetching`

### `download(_ remoteURL: URL)`

## struct `CaptureTranscriptSyncRecord : Codable, Equatable`

A completed sync, kept locally so reopening the capture shows the corrected
transcript without listening again. Keyed by the audio part it was aligned
against; a re-merged file invalidates it.

## struct `SegmentTiming : Codable, Equatable`

## struct `CaptureTranscriptSyncStore`

### `record(for conversationID: String)`

### `save(_ record: CaptureTranscriptSyncRecord, for conversationID: String)`

### `remove(for conversationID: String)`

### `applied(to conversation: ServerConversation)`

The stored sync applied to a freshly loaded conversation, or nil when
there is none or it was made against different audio parts.

## extension `TranscriptSegment`

### `retimed(start: TimeInterval, end: TimeInterval)`

## extension `ServerConversation`

### `onAudioClock(segments: [TranscriptSegment], startedAt: Date)`

The same conversation with its transcript on the audio's clock: segment
times are seconds into the media and `startedAt` is when the media begins.

## class `CaptureTranscriptResyncer : ObservableObject`

### `reset()`

## enum `Phase : Equatable`
