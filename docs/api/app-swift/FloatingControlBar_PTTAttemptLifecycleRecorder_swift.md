# `PTTAttemptLifecycleRecorder.swift`

<small>`FloatingControlBar/PTTAttemptLifecycleRecorder.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/PTTAttemptLifecycleRecorder.swift)</small>

## class `PTTAttemptLifecycleRecorder`

### `beginAttempt(mode: String, hubActive: Bool, micPermissionGranted: Bool)`

PTT press / attempt start. The transcription route `source` (hub / omni_stt /
batch_stt …) is resolved at finalization, not at press.

### `captureStartRequested()`

Capture-start requested (the async CoreAudio start is now in flight).

### `captureStartResolved(outcome: CaptureStartOutcome, statusClass: CaptureStartStatusClass)`

Capture-start resolved — accepted (IOProc running) or failed.

### `noteInputRoute(class routeClass: InputRouteClass, source: InputRouteSource)`

Record the input route at the moment capture was configured.

### `noteRouteChanged()`

A HAL device/format change was observed during the attempt (user plugged a
headset, a Bluetooth profile flipped, etc.). This is a known precursor of
silent capture and is recorded as a boolean flag, never the device identity.

### `ingestAudioChunk(_ pcm16k: Data)`

An audio chunk arrived from the capture callback. The peak is reduced to an
energy bucket and scanning stops once the first usable frame is found, so a
long successful turn does not pay a per-chunk cost. Raw PCM is not retained.

### `noteRelease()`

The user let go. Latched, because finalization is not always prompt: a turn
that arrives while the realtime hub is still warming holds its buffered
audio and is judged a second or more later, on the hub warm deadline or on
the connection landing. Measuring the hold as "now minus the press" there
would count that wait as part of the user's press and turn every accidental
tap on a cold hub into a capture failure.

Idempotent: the first call wins, so a re-entered finalization cannot extend
a hold that already ended.

### `recoveryTriggered(action: RecoveryAction)`

A recovery was requested for this attempt. Mints a bounded correlation id
that the *next judgeable* attempt resolves.

If a prior recovery is still pending (a non-judgeable turn left it
unresolved), the new id supersedes it: the prior triggering event already
recorded its own id, so only its *resolution* outcome becomes unknowable —
a rare two-recoveries-in-succession case where the prior outcome is
genuinely superseded by the fresh rebuild.

## enum `MillisecondsBucket : String`

What a bounded millisecond duration collapses into for remote querying.

## enum `AudioSecondsBucket : String`

What a bounded turn-audio duration collapses into for remote querying on
the product event (`floating_bar_ptt_ended`); the lifecycle event keeps
its rounded seconds and does not use this bucket.

## enum `FirstChunksEnergyBucket : String`

Energy class of the first received audio chunks — distinguishes a capture
that delivers real samples from one that delivers only zeros.

## enum `CaptureStartOutcome : String`

## enum `CaptureStartStatusClass : String`

Sanitized capture-start status class. Derived from `AudioCaptureError`, never
from the raw `OSStatus` or the unrestricted error description.

## enum `InputRouteClass : String`

## enum `InputRouteSource : String`

## enum `TurnDisposition : String`

## enum `TurnKind : String`

What the user used the PTT turn for, classified when the turn terminates.
Intent is only knowable once a route resolved it — a dictation is claimed
mid-hold (or by the closing decode) and closes through the voice-typing
pipeline; a question commits to an answer path. Cancels, too-short taps,
and silent discards happen before any intent exists and stay `unknown`
rather than being forced into a bucket they cannot support.

## enum `RecoveryAction : String`

## enum `FailureClass : String`

The four causally distinct failure boundaries the schema exists to separate,
plus the success / non-judgeable terminations. `recovery_outcome_*` is set on
the *next judgeable* attempt that resolves a prior capture rebuild, so a query
joins triggering and resolving attempts on `recovery_attempt_id`.

## enum `RecoveryOutcomeOfNextTurn : String`

## struct `Snapshot`

The redacted, joinable terminal snapshot handed to `DesktopDiagnosticsManager`.
