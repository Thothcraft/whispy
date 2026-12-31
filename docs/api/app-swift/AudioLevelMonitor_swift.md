# `AudioLevelMonitor.swift`

<small>`AudioLevelMonitor.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AudioLevelMonitor.swift)</small>

## class `AudioLevelMonitor : ObservableObject`

### `updateMicrophoneLevel(_ level: Float)`

Update microphone level - called from audio capture callback.
Throttled to ~5 Hz to prevent excessive SwiftUI re-renders.

### `updateVoicePlaybackLevel(_ level: Float)`

Update assistant voice playback level - called (on the main queue) from
the realtime PCM player's output tap. Un-throttled; see
`liveVoicePlaybackLevel`.

### `updateSystemLevel(_ level: Float)`

Update system audio level - called from audio capture callback.
Throttled to ~5 Hz to prevent excessive SwiftUI re-renders.

### `reset()`

Reset both levels to zero
