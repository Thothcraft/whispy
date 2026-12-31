# `SleepCaptureRearmPolicy.swift`

<small>`AppState/SleepCaptureRearmPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/SleepCaptureRearmPolicy.swift)</small>

## enum `SleepCaptureRearmSignal : Equatable`

DarkWake posts `willSleep` and keeps the process scheduled, but does not post
`didWake` until a later FullWake. Always-on capture has to restart from that
still-scheduled probe. A real wake still owns every mode except off.

## enum `SleepCaptureRearmAction : Equatable`

## enum `SleepCaptureRearmPolicy`

## extension `AppState`

### `armDarkWakeCaptureRearm()`

### `cancelDarkWakeCaptureRearm()`

### `claimSleepRestart(signal: SleepCaptureRearmSignal)`
