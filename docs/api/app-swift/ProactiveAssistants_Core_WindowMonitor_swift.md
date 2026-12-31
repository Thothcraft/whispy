# `WindowMonitor.swift`

<small>`ProactiveAssistants/Core/WindowMonitor.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/WindowMonitor.swift)</small>

## class `WindowMonitor : @unchecked Sendable`

Observer for NSWorkspace app activation notifications

### `start()`

Start observing app switches

### `stop()`

Stop observing app switches

### `getActiveWindowInfo() -> (appName: String?, windowTitle: String?, windowID: CGWindowID?)`

Instance method for getting active window info
