# `TranscriptFindField.swift`

<small>`MainWindow/Components/TranscriptFindField.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/TranscriptFindField.swift)</small>

## struct `TranscriptFindField : View`

Find-in-transcript control for the conversation Transcript header.

Closed, it is a magnifier icon button. ⌘F opens it and focuses the field. Open, it shows the
field, an "N of M" count, and previous and next buttons: ⌘G / ⇧⌘G, or Return / ⇧Return in the
field. The owner handles Esc (clear and close) at `.editing` priority, so Esc clears the search
before it leaves the transcript. Matching and stepping live in `TranscriptSearchModel`.
