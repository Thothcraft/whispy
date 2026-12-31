# `ProactiveCaptureStatusSnapshot.swift`

<small>`ProactiveAssistants/ProactiveCaptureStatusSnapshot.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/ProactiveCaptureStatusSnapshot.swift)</small>

## struct `ProactiveCaptureStatusSnapshot : Codable, Equatable, Sendable`

Coarse capture state exposed only to the non-production automation bridge.

This type deliberately has no app, window, title, path, screenshot, or exact
idle-duration fields. Keep additions privacy-safe and bucketed.
