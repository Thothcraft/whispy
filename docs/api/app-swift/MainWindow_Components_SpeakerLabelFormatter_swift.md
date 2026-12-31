# `SpeakerLabelFormatter.swift`

<small>`MainWindow/Components/SpeakerLabelFormatter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/SpeakerLabelFormatter.swift)</small>

## struct `SpeakerLabelFormatter`

### `label(isUser: Bool, personId: String?, speakerId: Int)`

"You", the person's name, or "Speaker N" (1-based).

### `participants(in segments: [TranscriptSegment])`

Distinct participants in order of first appearance.

### `transcript(_ segments: [TranscriptSegment])`

The plain-text transcript every copy action produces: "Name: text", blank line between turns.
