# `ProactiveExternalCaptureYield.swift`

<small>`ProactiveAssistants/Core/ProactiveExternalCaptureYield.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/ProactiveExternalCaptureYield.swift)</small>

## struct `ProactiveExternalCaptureYield`

Decides, once per capture tick, whether Omi must skip its periodic screen capture to
yield to an **external capture** in progress:

- a screenshot / screen-recording app frontmost (CleanShot, Shottr, macOS screenshot, …):
concurrent ScreenCaptureKit use stalls the user's capture UI for 20–60s (#6819), and
- an active outgoing call screen share (Zoom/Teams/Meet presenting): the same WindowServer
capture-arbitration contention has been observed to stop the user's share outright
(issue #10143).

Both conditions run the same pause/backoff state machine (`ProactiveScreenshotCaptureGate`):
pause every tick while the condition holds, then hold a short backoff after it clears so the
other app's teardown/editor UI isn't disturbed either.
Failure class: FC-concurrent-capture-contention.
