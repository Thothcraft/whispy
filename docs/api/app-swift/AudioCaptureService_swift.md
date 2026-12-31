# `AudioCaptureService.swift`

<small>`AudioCaptureService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AudioCaptureService.swift)</small>

## class `AudioCaptureService : @unchecked Sendable`

Service for capturing microphone audio as 16-bit PCM at 16kHz
Uses CoreAudio IOProc directly on the default input device to avoid
AVAudioEngine's implicit aggregate device creation, which degrades
system audio output quality (especially Bluetooth A2DP → SCO switch).

### `bindCaptureRoute(deviceID: AudioDeviceID, isBuiltIn: Bool, isBluetooth: Bool)`

Bind metadata while the old IOProc is quiescent and before the new one
starts. Quiet-window classification is then a pure snapshot read.

### `resetSilentMicWatchdog()`

### `evaluateSilentMicWindow(peak: Int16, isBluetooth: Bool, now: CFAbsoluteTime)`

Classify one closed ~1-second watchdog window and update re-arm bookkeeping.

Returns a `SilentMicDetection` when the mic has been silent for
`silentMicWindowThreshold` consecutive windows and the watchdog is armed — the
caller then invokes `onSilentMicDetected`. Returns `nil` otherwise. After a fire the
watchdog suppresses re-detection until `silentMicRecoveryCooldown` has elapsed, then
re-arms, so a mic that recovered and later re-wedged (or a recovery that did not take)
is detected again — bounded by `maxSilentMicFiresPerEpisode` so an unrecoverable mic
cannot loop the recovery path forever.

`internal` (not `private`) so the recover-more-than-once-per-session contract can be
unit-tested without driving real CoreAudio buffers.

### `startCapture(onAudioChunk: @escaping AudioChunkHandler, onAudioLevel: AudioLevelHandler? = nil)`

Start capturing audio from microphone
- Parameters:
- onAudioChunk: Callback receiving 16-bit PCM audio data chunks at 16kHz
- onAudioLevel: Optional callback receiving normalized audio level (0.0 - 1.0)

### `stopCapture()`

Stop capturing audio

### `waitForPhysicalStop()`

Wait until every CoreAudio stop/destroy operation already enqueued by
`stopCapture()` has completed. Effective-owner replacement uses this as
a hard physical boundary before the new owner becomes visible.

## struct `InputDevice : Hashable`

A currently available CoreAudio input device. `uid` stays stable when
CoreAudio assigns a different numeric device ID after reconnecting it.

## enum `SilentMicRecoveryAction`

## struct `SilentMicDetection`

## enum `AudioCaptureError : LocalizedError`
