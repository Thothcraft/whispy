# `SystemAudioMuteController.swift`

<small>`FloatingControlBar/SystemAudioMuteController.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/SystemAudioMuteController.swift)</small>

## class `SystemAudioMuteController`

### `muteForListening()`

Mute the default output device if audio is currently playing through it.
Idempotent — safe to call repeatedly while already muted.

### `defaultOutputReadiness()`

Current readiness of the default output device for hearing PTT responses.

### `restore()`

Restore whatever `muteForListening()` changed. No-op if we hold no mute.

## enum `OutputReadiness : Equatable`
