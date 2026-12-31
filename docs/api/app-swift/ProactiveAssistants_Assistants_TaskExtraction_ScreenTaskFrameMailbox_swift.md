# `ScreenTaskFrameMailbox.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskFrameMailbox.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskFrameMailbox.swift)</small>

## class `ScreenTaskFrameMailbox : @unchecked Sendable`

Keep pixels in a removable slot; stream wakeups never retain excluded pending frames.

## enum `Kind : Sendable`

### `enqueue(_ frame: CapturedFrame, kind: Kind)`

### `take() -> (CapturedFrame, Kind)`

### `purge(app: String)`

## extension `Notification .Name`
