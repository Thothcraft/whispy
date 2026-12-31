# `RewindCaptureState.swift`

<small>`Rewind/UI/RewindCaptureState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/RewindCaptureState.swift)</small>

## struct `RewindCaptureState : Equatable`

Monitoring is transient runtime state. It must never overwrite a user's
persisted capture preference because recovery can restart monitoring.
