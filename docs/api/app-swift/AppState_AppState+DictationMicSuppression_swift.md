# `AppState+DictationMicSuppression.swift`

<small>`AppState/AppState+DictationMicSuppression.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+DictationMicSuppression.swift)</small>

## extension `AppState`

### `ensureDictationMicSuppressionMonitor()`

### `stopDictationMicSuppressionMonitor()`

## extension `AnalyticsManager`

### `ambientDictationMicSuppressed(dictationApp: String, durationSeconds: TimeInterval)`

One completed window in which ambient capture muted its microphone contribution because a
dictation app held the mic. `dictationApp` is a bundle ID — a bounded dimension, never text.
