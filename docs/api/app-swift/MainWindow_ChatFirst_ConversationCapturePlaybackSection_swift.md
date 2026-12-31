# `ConversationCapturePlaybackSection.swift`

<small>`MainWindow/ChatFirst/ConversationCapturePlaybackSection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/ConversationCapturePlaybackSection.swift)</small>

## struct `ConversationCapturePlaybackSection : View`

Source-specific transport embedded in the canonical transcript. Transcript
bubbles own precise moment seeking, so playback no longer creates a second
transcript-like list ahead of the conversation summary.

### `signed(_ seconds: TimeInterval)`
