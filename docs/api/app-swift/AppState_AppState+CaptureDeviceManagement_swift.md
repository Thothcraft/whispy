# `AppState+CaptureDeviceManagement.swift`

<small>`AppState/AppState+CaptureDeviceManagement.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+CaptureDeviceManagement.swift)</small>

## extension `AppState`

### `handleSilentMicFallback(detection: AudioCaptureService.SilentMicDetection)`

Fall back from a silent Bluetooth mic to the built-in microphone.
Triggered by `AudioCaptureService.onSilentMicDetected`.

### `reapplyPreferredMicrophone(deviceID: AudioDeviceID, deviceName: String?)`

Re-pin live mic capture onto a reappeared preferred device **without** ending the
session. The monitor's former full `stopTranscription`+`startTranscription` restart
emitted a Stopped/Started pair and split the conversation on every qualifying
device-list event — a flapping Bluetooth headset became a visible capture loop
(SCA-526). An in-place swap costs a brief capture gap and keeps the session,
conversation, and attempt identity intact.

### `handleSharedMicrophoneSignalRecovered(from service: AudioCaptureService)`
