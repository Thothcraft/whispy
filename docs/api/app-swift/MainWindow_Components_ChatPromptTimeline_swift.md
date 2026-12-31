# `ChatPromptTimeline.swift`

<small>`MainWindow/Components/ChatPromptTimeline.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatPromptTimeline.swift)</small>

## enum `ChatPromptTimelineMetrics`

Geometry for the prompt timeline, kept pure so the placement, the collision
floor and the proximity ramp are all exercised without a hover.

## struct `ChatPromptTimeline : View`

A column of hairline marks floating in the empty gutter right of the
transcript: one per user prompt, placed at that prompt's real position in the
document. Marks grow leftwards as the cursor nears them, the one being read
stays lit, and hovering shows the prompt with the start of its reply.

There is deliberately no track, no panel and no background. The marks sit on
whatever the surface already is; anything more would put a second scrollbar
beside the real one.

## struct `ChatPromptTimelineOverlay : View`

Mounts the timeline over a transcript, and decides whether it belongs there
at all.

The rail is a visual overlay on the trailing edge: hairline marks, a hover
preview, no reserved column. The native scroll indicator stays `.never` so
its width cannot participate in a transcript layout feedback loop.
