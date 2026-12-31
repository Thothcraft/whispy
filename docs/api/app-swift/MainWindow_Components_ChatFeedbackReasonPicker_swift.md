# `ChatFeedbackReasonPicker.swift`

<small>`MainWindow/Components/ChatFeedbackReasonPicker.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatFeedbackReasonPicker.swift)</small>

## struct `ChatFeedbackReasonPicker : View`

One-click "what went wrong" row, shown under a bubble after a thumbs-down.

Deliberately an inline row rather than a modal sheet: the reason is a
nicety, not a toll. The thumbs-down is already recorded by the time this
appears, so a user who ignores it loses nothing — they keep reading, and the
report records that turn's reason as "not captured".
