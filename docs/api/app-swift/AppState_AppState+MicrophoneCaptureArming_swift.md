# `AppState+MicrophoneCaptureArming.swift`

<small>`AppState/AppState+MicrophoneCaptureArming.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+MicrophoneCaptureArming.swift)</small>

## extension `AppState`

### `configureSharedCaptureWatchdog(_ service: AudioCaptureService)`

Arm microphone + system audio capture for the session. Actual capture is managed by
`reconcileCapture()` according to the System Audio mode + meeting state:
- Always / Never: the microphone runs for the whole session (system audio per mode).
- Only during meetings: nothing is captured until a call is detected, then mic + system
start, and both pause when the call ends — so the mic (and its indicator) stays off
outside meetings.
Captured audio is mixed into one mono stream (cloud) or fed to separate Parakeet instances
(local) so calls/videos/music end up in the transcript alongside the user's voice.
Silent-mic watchdog: CoreAudio can report a healthy IOProc while a Bluetooth, USB, or
built-in input returns only zeros. Listen/manual/Quick Note all flow through here, so
they must opt into all-transport detection just as PTT does. Shared by the session-arm
path and the preferred-microphone swap in startMicCaptureIfNeeded().

### `startMicrophoneAudioCapture(userInitiated: Bool = false)`
