# `SharedCaptureSilentMicRecoveryPolicy.swift`

<small>`AppState/SharedCaptureSilentMicRecoveryPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/SharedCaptureSilentMicRecoveryPolicy.swift)</small>

## struct `CoreAudioCaptureRecoveryRequest`

## enum `Scope`

## struct `CoreAudioCaptureRecoveryEffects`

## enum `SharedCaptureSilentMicRecoveryPolicy`

Terminal policy for the shared microphone capture path used by listening,
manual recording, and Quick Note. `AudioCaptureService` is deliberately
recreated during recovery, so the cross-rebuild cap belongs here.

## enum `Action : Equatable`

## enum `MicrophoneCaptureAuthorizationPolicy`

Authorization gate for arming microphone capture.

CoreAudio HAL capture never triggers the system microphone prompt on its own: with a
notDetermined or revoked TCC entry it "succeeds" and delivers zero samples forever,
which the silent-mic watchdog reads as dead hardware. Every decision the gate makes
lives here so the denied/revoked path is testable without a TCC database.

## enum `Action : Equatable`

## enum `TerminalAlert : Equatable`

Which terminal alert the exhausted silent-mic watchdog shows. An unauthorized app
receives exactly the zero-sample symptom, so permission is checked before blaming
the hardware and sending the user to swap microphones.

## enum `SilentMicRoutePolicy`

Which input device a rebuilt capture stack must use.

The alert loop this exists to prevent: a silent Bluetooth mic triggers a fallback onto
the built-in device, then the next watchdog trip rebuilds the CoreAudio stack from the
*system default* — still the silent device — and the two fight until the recovery cap is
hit and the user gets a modal. A heal that a rebuild can undo is not a heal.
