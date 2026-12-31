# `ArmedCaptureRecoveryPolicy.swift`

<small>`AppState/ArmedCaptureRecoveryPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/ArmedCaptureRecoveryPolicy.swift)</small>

## struct `ArmedCaptureRecoveryPolicy`

Decisions for an automatic microphone start whose route is temporarily silent.
The caller supplies time and signals; this type owns no timer, audio, or STT resource.

## enum `State : Equatable`

## enum `Signal : String`

## enum `Action : Equatable`

## enum `PresenceReason : String`

## struct `ArmedLifecycleEventPolicy`

Bounds and deduplicates retry_skipped telemetry independently from the
entered/retry lifecycle event budget.
