# `ScreenCaptureManager.swift`

<small>`FloatingControlBar/ScreenCaptureManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/ScreenCaptureManager.swift)</small>

## class `ScreenCaptureManager`

## struct `DetailTile : Equatable`

A native-resolution sub-region of a screenshot, sized so a vision model
receives it without provider-side downscaling.

## struct `ChatScreenshotCapture`

Result of a chat-tool screen capture: the full-screen file plus
native-resolution detail tiles for large (Retina) displays.
