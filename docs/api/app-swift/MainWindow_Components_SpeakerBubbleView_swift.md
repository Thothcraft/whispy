# `SpeakerBubbleView.swift`

<small>`MainWindow/Components/SpeakerBubbleView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/SpeakerBubbleView.swift)</small>

## struct `SpeakerBubbleView : View`

One transcript turn as a chat bubble. The saved transcript and the live capture both render
through it, so a meeting looks the same while it is recorded and after it is saved: name · time
in the name row, the user's bubble in `Ink.rowFillHover`, every other speaker in their
`PageGlass.speakerTints` tint, the same avatar, and `SpeakerLabelFormatter` naming.

## struct `Translation : Equatable`
