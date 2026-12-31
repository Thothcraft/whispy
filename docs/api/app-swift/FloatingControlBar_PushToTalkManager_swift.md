# `PushToTalkManager.swift`

<small>`FloatingControlBar/PushToTalkManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/PushToTalkManager.swift)</small>

## struct `PTTSilentMicRecoveryPolicy`

## enum `RecoveryOutcome : String, Equatable`

## struct `DiscardedTurnDecision : Equatable`

## enum `PushToTalkBarRevealPolicy`

Routes a shortcut press through the reveal decision. Both PTT entry points call this,
so injecting `reveal`/`start` in a test exercises the shipping ordering rather than a
restatement of it.

The bar used to swallow the very press that revealed it, which cost the start sound,
the listening animation and — a double tap being two presses — locked mode. That bit
every press on a second display, where following the cursor re-places the window so it
is routinely not yet visible.

## struct `ModifierOnlyPTTActivationGate`

Modifier-only shortcuts (Option, Fn, etc.) overlap with normal text editing:
Option-arrow navigation and dead-key entry first emit `flagsChanged`, then a
normal key-down. Do not let that first modifier event barge into an active
spoken reply before the accompanying editing key arrives.

The gate deliberately has no timing policy. `PushToTalkManager` supplies the
short hold delay, while this model makes the admission/cancellation contract
deterministic and independently testable.

## enum `Action : Equatable`

## extension `Notification .Name`

## struct `PTTOwnerBoundarySnapshot : Equatable`

## class `PushToTalkManager : ObservableObject`

### `visibleScreenText(timeout: TimeInterval)`

OCR text of this turn's pre-overlay frame, waiting briefly for the in-flight OCR when the
realtime model escalates before it finished. Nil when no turn is capturing.

### `setup(barState: FloatingControlBarState)`

### `configureVoiceTurnCoordinator(barState: FloatingControlBarState)`

### `cleanup()`

### `enterLockedListening()`

### `startListeningForPhysicalScreenEvidenceTest()`

Physical-keypress listening without the automation capture bypass, so tests can
assert that pre-overlay compositor capture still runs before `captureStarted`.

### `cancelListening()`

Cancel PTT without sending — used when conversation is closed mid-PTT.

### `beginPushToTalkForAutomation()`

### `beginRealtimePushToTalkForAutomation()`

### `injectRealtimePTTAutomationAudio(_ pcm16k: Data)`

### `voiceTypingAutomationDiagnostics()`

Harness-visible state of the voice-typing pipeline for the current or
most recent turn. Bounded scalars only.

### `quickTapPushToTalkForAutomation()`

Mirrors one *quick tap* of a modifier-only shortcut: the release lands inside
`modifierOnlyShortcutActivationDelay`, so no turn starts. Two of these inside the
double-tap window must lock, which is what the physical key does and what no other
automation entry point can express (`ptt_stop` mirrors a long-hold release).

### `endPushToTalkForAutomation()`

### `finalize()`

### `captureScreenEvidenceForAutomation(turnID: VoiceTurnID)`

Non-production PTT probes use the same pre-overlay capture path as a physical shortcut
press. The turn ID is supplied by the controller harness because it deliberately bypasses
the floating overlay, but it still captures once, before `beginTurn` can send provider
input. This makes current-screen regressions reproducible without synthetic screenshots.

### `releaseParkedMicCapture()`

Release the parked warm capture (if any) and hand it back so the caller
can await its HAL teardown before opening the same device. Used by the
ambient transcription start path to guarantee the two capture owners'
IOProcs never overlap on one device.

### `releaseInFlightWarmCapture()`

Give up a warm capture whose start has not resolved.

Neither `stopCapture()` nor `waitForPhysicalStop()` is a boundary here.
`AudioCaptureService.stopCapture` returns immediately while `isCapturing` is
false, and `isCapturing` only flips at the *end* of the HAL setup — so for
the whole ~900 ms window this warm-up exists to hide, a stop is a no-op and
`waitForPhysicalStop` degrades into "wait for the start to finish", handing
the caller a capture that is now running. Clearing the reference is what
tells the start's own completion to stop and drain the capture instead of
parking it, and `drainInFlightWarmCapture` is how a caller waits for that.

Idempotent, and it keeps the handle rather than returning it: terminal
cleanup and capture rebuilds have no async boundary to await on, and if
releasing there consumed the handle it would disarm the wait every *other*
caller makes — including the owner-transition drain.

### `drainInFlightWarmCapture(timeout: TimeInterval? = displacedWarmCaptureWaitSeconds)`

Release a warm capture and wait for its teardown.

`timeout: nil` waits as long as it takes. Nothing uses it: even the owner
transition takes a bound, because the thing being protected is weaker than
the risk. A warm lease is created parked and is never renewed, so it cannot
admit a frame into any turn under any owner — the INV-AUTH-1 exposure is "an
IOProc is briefly open", not "the previous owner's audio reaches the next
one" — while an unbounded wait sits on a `startCapture` that has no timeout
at all and would freeze an account switch behind a wedged `coreaudiod`.
A warm capture that outlives any of these waits is still stopped by its own
completion; only the overlap guarantee is given up.

Waits on the handle rather than `Task.value` under a bound because awaiting
a non-throwing task ignores cancellation, so it cannot be given a deadline.

### `schedulePTTCaptureWarmup(trigger: PTTWarmCaptureAdmission.Trigger)`

Ask for a warm capture on the next main-actor hop. Used from paths that are
still inside a turn's teardown, where opening the device now would race the
terminal cleanup that is about to release it.

### `prewarmMicCapture(trigger: PTTWarmCaptureAdmission.Trigger)`

Open a microphone capture *before* the user's first press and park it in the
existing keep-alive, so the press adopts a running IOProc instead of paying
CoreAudio's start latency inside the hold.

This is the 0→1 fix: on a fresh install the first hold after onboarding is
the one that gets `capture_start_outcome=requested` and never `accepted`,
and it is reported back to the user as "Hold longer to record". There is no
second mechanism here — it opens exactly the capture `startMicCapture` would
have opened and hands it to `parkMicCapture`, so the adoption path, the
keep-alive expiry, and the device-contention rules are the ones already in
production.

Nothing the user did is behind this, which is why admission is stricter than
a press: it refuses unless routing has resolved a device that is safe to
hold open unattended (never an explicit microphone choice, never Bluetooth —
see `unattendedWarmCaptureRoute`), it re-checks the device it actually
opened before keeping it, and it never raises a permission prompt.

INV-VOICE-1: no turn events are published and no lifecycle authority is
taken. The lease is created parked, so every frame the device delivers
before a real turn adopts it is dropped inside `snapshotIfActive()`.

### `undoLastDictation()`

### `undoLastDictationAfterMenuTracking()`

Menu tracking can temporarily own AX focus. Execute after AppKit returns
to the default run-loop mode; the action still revalidates the exact editor.

### `latchSilentTypeForTurnStart(turnID: VoiceTurnID?)`

Latches Silent Type at turn start, before anything can fail mid-turn.

The delivery close path used to be the only place that named the turn as
suppressed — but a realtime provider failure while the dictation is still
finalizing reaches interrupted-turn recovery earlier, and recovery with no
receipt to stand down on journals the very text the toggle keeps out of
the chat. Arming at turn start means every recovery path mid-turn sees the
receipt. The toggle is read once per turn, so a mid-turn flip cannot
produce half-suppressed behavior. A turn that reaches the hub's commit is
a question, and `RealtimeHubController.commitTurn` ends the suppression
there; until then a question that dies mid-hold also stands recovery down
— the fail-closed direction for a privacy toggle.

## struct `DictationRun`

What one pass of the dictation pipeline produced. Bounded scalars plus
the texts, for the closing turn and for the automation bridge alike.

## extension `PushToTalkManager`

## class `MicCaptureLease : @unchecked Sendable`

Routing state the mic-frame closures consult per chunk. Lock-guarded so a
parked capture can be leased to a later turn without reinstalling IOProc
closures. Deliberately a top-level type: nesting it in the @MainActor
manager would inherit that isolation and forbid the lock calls the
@Sendable audio closures make off the main actor.
@unchecked Sendable: every stored property is read and written under `lock`.

### `renew(generation: UInt64, batchMode: Bool, turnID: VoiceTurnID)`

### `setParked(_ value: Bool)`

Marks the lease revoked while its capture idles in the keep-alive park,
so audio callbacks can drop frames synchronously instead of allocating a
main-actor task per buffer for up to the whole park window.

### `snapshotIfActive() -> (generation: UInt64, batchMode: Bool, turnID: VoiceTurnID)`

Snapshot for frame authority — nil while parked (frame must be dropped).

### `snapshot() -> (generation: UInt64, batchMode: Bool, turnID: VoiceTurnID)`

## Functions

### `omniDidConnect()`

### `omniDidReceiveInputTranscript(_ text: String, isFinal: Bool, itemID: String?)`

### `omniDidReceiveAudio(_ pcm24k: Data)`

### `omniDidFinishTurn()`

### `omniDidError(_ message: String)`
