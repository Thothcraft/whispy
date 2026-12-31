# `CaptureAttemptOutcomeTelemetry.swift`

<small>`AppState/CaptureAttemptOutcomeTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/CaptureAttemptOutcomeTelemetry.swift)</small>

## struct `CaptureAttemptOutcomeState`

Privacy-bounded terminal record for one armed ambient-capture attempt.

The retention investigation (Sep 2026) could not tell no-opportunity,
idle Meetings wait, explicit cancel, silent capture failure, and pending
finalization apart, because `Desktop Recording Started` only observes the
armed state and `Memory Created` only observes the accepted output. This
model carries the bounded, content-free dimensions of ONE attempt — from
`startTranscription` arming to the session's terminalization in
`clearTranscriptionState` — so those dispositions can be counted.

It is the ambient-capture sibling of `PTTAttemptLifecycleRecorder` (which
owns PTT turns and must not be overloaded for ambient capture).

Privacy boundary: every field is a low-cardinality bucket, boolean, or
opaque per-attempt UUID. No transcript text, audio, sample counts, device
names, file paths, or error strings — detail stays in the local log,
`Desktop Recording Error`, and the error log.

### `terminalReason(for finalizationReason: TranscriptionFinalizationReason)`

Disposition of this attempt for the terminal event.

## enum `Intent : String`

How the attempt was armed. Only intents already distinguished by the
arming code are modeled; there is no third "armed" producer today.

## enum `TerminalReason : String`

Coarse disposition of the attempt at terminalization. `idle_waiting_meeting`
is an expected Meetings-mode wait and must never be classified as `error`;
`pending` is only emitted by the next-run crash-recovery hook for attempts
whose process died mid-flight (their dimensions died with the process, so
the recovery record carries only the join key).

## enum `CaptureAttemptAcceptanceRegistry`

## class `CaptureAttemptFirstAudioFrameLatch : @unchecked Sendable`

Audio chunks arrive on capture-queue threads; this latch coalesces
"first chunk observed" into at most one main-actor note per capture start.
Idempotent against the attempt state it feeds, so a paused/resumed or
rebuilt capture re-arming a fresh latch cannot double-count.

### `noteFirstAudioFrame(_ note: @escaping @MainActor () -> Void)`
