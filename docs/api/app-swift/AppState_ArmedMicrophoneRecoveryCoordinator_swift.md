# `ArmedMicrophoneRecoveryCoordinator.swift`

<small>`AppState/ArmedMicrophoneRecoveryCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/ArmedMicrophoneRecoveryCoordinator.swift)</small>

## struct `ArmedChangeSignalGate`

## struct `InputSnapshot : Equatable`

## struct `DisplaySnapshot : Equatable`

## enum `Decision : Equatable`

## class `CaptureProbeAudioGate : @unchecked Sendable`

The cloud mixer runs off the main actor. A probe cannot send any mixed
system audio to paid STT until the microphone itself proves live.

### `setOpen(_ value: Bool)`

### `forward(_ audio: Data, to sink: (Data) -> Void)`

## class `ArmedMicrophoneRecoveryCoordinator`

### `signal(_ signal: ArmedCaptureRecoveryPolicy.Signal)`

### `recovered()`

### `cancel()`
