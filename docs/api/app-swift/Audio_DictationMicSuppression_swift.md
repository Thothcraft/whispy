# `DictationMicSuppression.swift`

<small>`Audio/DictationMicSuppression.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/DictationMicSuppression.swift)</small>

## enum `DictationMicSuppressionPolicy`

Ambient capture ignores the microphone while a dictation app holds it.

A dictation tool (Wispr Flow, superwhisper, macOS Dictation, …) opens the microphone for
exactly as long as the user holds its hotkey. Ambient capture hears the same speech, so every
dictation became a conversation — and a dictation longer than the backend discard gate's
100-word early exit was never even considered for discard. The transcript cannot tell a
dictation from a monologue; the microphone's *co-consumer* can. CoreAudio reports which
processes are running input (`ConferencingApps.bundleIDsRunningInput`), so while a catalogued
dictation app holds the mic and no call surface does, the mic contribution to ambient capture
is replaced with the same length of PCM16 silence for exactly that window.

Deliberately a catalog, not "any non-call process": a generic rule fires on in-person
recorders (Voice Memos, Granola's in-person mode) and could only be made safe by retracting
speech after the window closes. Deliberately "call wins": dictating during a Zoom or Meet call
keeps everything, because the call app is also running input.

## enum `Verdict : Equatable`

## enum `Reason : String, Equatable`

## class `DictationMicSuppressionGate : @unchecked Sendable`

The one bit shared between the monitor (main actor) and the microphone chunk callback
(CoreAudio's IO thread). Reads are lock-protected rather than atomic so the gate has no
dependency beyond Foundation; a chunk arrives every few tens of milliseconds, so the cost is nil.

### `gated(_ chunk: Data)`

The chunk ambient capture should consume: the input unchanged, or the same number of bytes
of PCM16 silence. Length is preserved so the mixer's liveness tracking and the local
transcriber's cadence see an uninterrupted stream; the silent-mic watchdog is unaffected
because it measures the raw HAL buffers before this callback runs.

## class `DictationMicSuppressionMonitor`

### `start()`

### `stop()`

Stop polling. An open window is closed and reported so its duration is never lost, and the
gate is released so a capture that outlives the monitor is never left muted.

### `apply(runningInputBundleIDs: [String])`

Apply one sample. Public to the module so tests can drive the state machine without a clock
or CoreAudio.

## struct `ClosedWindow : Equatable`
