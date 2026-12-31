# `ProactiveAssistantsPlugin+CaptureStatus.swift`

<small>`ProactiveAssistants/ProactiveAssistantsPlugin+CaptureStatus.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/ProactiveAssistantsPlugin+CaptureStatus.swift)</small>

## extension `ProactiveAssistantsPlugin`

### `automationCaptureStatusSnapshot()`

Read-only, privacy-safe state for named-bundle QA. This intentionally exposes only
coarse buckets and fixed gate labels: callers must be able to tell whether capture
can run without receiving the active app, window title, exact idle duration, or any
screenshot content.
