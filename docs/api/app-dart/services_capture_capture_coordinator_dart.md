# `capture_coordinator.dart`

<small>`services/capture/capture_coordinator.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_coordinator.dart)</small>

## enum `CaptureSource`

Capture ownership coordinator: the single admission and ordering authority
for "one live source at a time" (CAPTURE_POLICY.md). Every
ownership-relevant entry becomes a [CaptureEvent] through [dispatch]; the
pure reducer [transitionCapture] maps (state, event, environment) to the
next [CaptureCoordinatorState] plus ordered [CaptureEffect]s, and the
dispatcher executes them through [CaptureEffectPorts] before publishing the
committed state and its durable snapshot. Fail-closed on effect failure.
See CAPTURE_ARCHITECTURE.md for invariants and the staged migration table.
Which source can own the capture channel.

## enum `CaptureTransport`

How a source captures: realtime socket streaming or Transcribe Later
(native .bin writer, no socket).

## enum `SuspendReason`

Who suspended a capture.

## enum `CapturePhase`

The single explicit capture phase. The reducer is the only writer.

## class `ActiveCaptureSession`

The capture session a phase currently runs. Immutable; a fresh
[sessionKey] is minted for every new ownership session while [recordingId]
carries the client conversation id once the start effect mints it.

## class `SuspendedCapture`

A capture pushed onto the LIFO suspension stack while another source owns
the channel. Everything needed to put it back is recorded here.

## class `ConnectedDevice`

Pendant identity as the coordinator tracks it. The controller keeps the
rich [BtDevice]; ownership decisions only need id + type.

## class `CaptureCoordinatorState`

Immutable coordinator state. Every field needed to reason about ownership
is explicit; nothing about hardware health is claimed beyond the last
committed transition.

### `tryParse(String? encoded)`

Parses a persisted snapshot. Returns null on every malformed or
unsupported representation; the caller restores idle.

## class `CaptureEnvironment`

Inputs the reducer needs that live outside coordinator state. Sampled once
per dequeued event so a queued event decides on the conditions at the
moment it runs, not when it was posted.

### `phoneTransport([bool? batchMode])`

Mirrors [selectPhoneMicSessionMode] so the reducer can phase the session
before the start effect picks the same mode. [batchMode] overrides the
persisted flag for a transition that is changing it.

## class `PhoneStartRequested extends CaptureEvent`

`streamRecording`. [resumePolicy] mirrors the resumeCapture argument: an
explicit start unmutes and captures the pre-start policy for restore.

## class `PhoneStopRequested extends CaptureEvent`

`stopStreamRecording`. [userStop] selects the user-stop policy restore;
[resumeSuspendedPendant] maps resumeHandedOffPendant.

## class `SystemSurfaceTarget`

The recording and conversation a Live Activity card showed when it was tapped.

## class `StaleSystemSurfaceTarget`

The result of a card tap whose recording or conversation was replaced before
the tap was applied; nothing ran.

## class `FinishRequested extends CaptureEvent`

`finishCapture`: stop and process the phone conversation before a pendant
it took over from resumes.

## class `PauseCaptureRequested extends CaptureEvent`

`pauseCapture`: pause whichever source currently owns capture.

## class `ResumeCaptureRequested extends CaptureEvent`

`resumeCapture`: resume the source pause paused.

## class `OfflineMuteToggled extends CaptureEvent`

`toggleOfflineMute`.

## class `DeviceStartRequested extends CaptureEvent`

`streamDeviceRecording(device:)` — a pendant start or a check-only entry.
The [BtDevice] is carried for the stage body; the reducer stores only its
identity in state.

## class `DeviceStopRequested extends CaptureEvent`

`stopStreamDeviceRecording`.

## class `DeviceUpdated extends CaptureEvent`

`updateRecordingDevice` — connect, disconnect (null), or identity update.

## class `ReconnectGraceElapsed extends CaptureEvent`

A wake only: the reducer checks the authoritative deadline on every event.

## class `CaptureIdentityChanged extends CaptureEvent`

## class `PhoneBatchStartRequested extends CaptureEvent`

`startPhoneMicBatchForTesting` — a direct batch start without the
`streamRecording` prelude.

## class `DevicePauseRequested extends CaptureEvent`

`pauseDeviceRecording` / `resumeDeviceRecording`.

## class `DeviceResumeRequested extends CaptureEvent`

## class `CallStateChanged extends CaptureEvent`

`_onOmiCallStateChanged` — the reducer re-reads the call state from the
environment at run time like the queued switch did.

## class `MicInterruptionChanged extends CaptureEvent`

`_onMicInterruption`.

## class `NativeMicStalled extends CaptureEvent`

`_onMicStalled` / `_onBatchStalled` — the reducer picks the lane.

## enum `CaptureLivenessReason`

## class `CaptureLivenessFailure extends CaptureEvent`

A bounded watchdog observation tied to the session that was sampled.

## class `AppForegrounded extends CaptureEvent`

`onAppResumed`.

## class `SocketClosed extends CaptureEvent`

Socket listener callbacks.

## class `SocketConnected extends CaptureEvent`

## class `SocketError extends CaptureEvent`

## class `KeepAliveTick extends CaptureEvent`

The keep-alive periodic reached its reconnect branch.

## class `BatchModeSetRequested extends CaptureEvent`

`setBatchMode`. The stage returns the accepted flag.

## class `TranscriptionSettingsChanged extends CaptureEvent`

`onTranscriptionSettingsChanged`.

## class `RecordProfileChanged extends CaptureEvent`

`onRecordProfileSettingChanged`.

## class `OnboardingBatchChanged extends CaptureEvent`

`suspendBatchModeForOnboarding` / `restoreBatchModeAfterOnboarding`.

## class `LaunchRecovery extends CaptureEvent`

`_recoverPhoneRestoreMarker` — a phone recording left its policy intent
persisted across a process boundary; restore it.

## class `CheckPhonePermission extends CaptureEffect`

Non-mutating phone-start admission preflight: requests the OS mic
permission once and reports the grant. It runs before any suspend,
teardown or mint; a `false` result abandons the transition untouched.

## class `PolicyWrite extends CaptureEffect`

Write the shared capture policy (CAPTURE_POLICY.md). The port returns the
committed revision and whether a newer intent superseded this write.

## class `BleStreamStop extends CaptureEffect`

Stop the pendant's Dart BLE stream (and optionally the native background
route) — `_closeBleStream`.

## class `BleStreamStart extends CaptureEffect`

(Re)open the pendant's Dart BLE stream — `_initiateDeviceAudioStreaming`.

## class `SocketOpen extends CaptureEffect`

Open the transcription socket. [ensureOnly] skips the open when the socket
is already connected (phone resume). Config mirrors `_initiateWebsocket`.

## class `SocketClose extends CaptureEffect`

## class `NativeMicStart extends CaptureEffect`

Native phone mic start for a transport: live resumes the existing mic
recording; batch starts a native .bin session.

## class `NativeMicStop extends CaptureEffect`

## class `NativeWriterGate extends CaptureEffect`

Per-source native writer gate. Interface only — no native implementation
exists yet; batch pendant↔phone handoff stays refused until this lands.

## class `WalFinalize extends CaptureEffect`

Drain the in-memory WAL tail to disk.

## class `WalSessionRoll extends CaptureEffect`

Roll the capture session identity at a WAL/session boundary.

## class `MintRecording extends CaptureEffect`

Mint the recording id for a fresh session. The port returns the id, which
the dispatcher folds into the committed active session.

## class `RunStage extends CaptureEffect`

Run a migrated composite transition body on the controller (the staged
migration seam — see CAPTURE_ARCHITECTURE.md).

## class `ReconnectObservationStage extends CaptureStage`

## class `UpdateRecordingDeviceStage extends CaptureStage`

## class `ResolveDeviceMuteStage extends CaptureStage`

Read and apply device mute before the staged session opens transport.

## class `DeviceMuteResolved`

The confirmed reconnect policy, resolved before capture admission opens.

## class `StartDeviceSessionStage extends CaptureStage`

`streamDeviceRecording` after mute resolution: session roll, location,
reset and streaming init. [promptLocation] mirrors the old
`promptIfDenied: device != null`.

## class `StopDeviceSessionStage extends CaptureStage`

## class `PersistDeviceMuteStage extends CaptureStage`

Confirm a user-requested pendant mute before changing the local policy.
Automatic uplink silence must not persist a hardware mute.

## class `PauseDeviceTailStage extends CaptureStage`

Post-mute tail of `pauseDeviceRecording`.

## class `ResumeDeviceTailStage extends CaptureStage`

Post-unmute tail of `resumeDeviceRecording`.

## class `SuspendPendantStage extends CaptureStage`

`_handOffPendant`: close the pendant's stream; for the phone reason also
process its conversation and close its recording.

## class `ConvertCallSuspensionStage extends CaptureStage`

A pendant paused for a call gets taken by the phone instead: its recording
ends here and it comes back when the phone finishes.

## class `ResumeSuspendedPendantStage extends CaptureStage`

Call-resume tail: restore the suspended pendant in the state it was in.

## class `StartPhoneSessionStage extends CaptureStage`

`streamRecording` after admission bookkeeping: marker/unmute already ran
as effects; this runs the session tail.

## class `WritePhoneRestoreMarkerStage extends CaptureStage`

Persisted while a phone recording is live so a process death cannot leave
the next launch muted.

## class `ClearPhoneRestoreMarkerStage extends CaptureStage`

## class `StopPhoneLiveStage extends CaptureStage`

Live phone teardown (`stopStreamRecording` non-batch tail).

## class `StopPhoneBatchStage extends CaptureStage`

Batch phone teardown.

## class `StopPhonePolicyRestoreStage extends CaptureStage`

Conditional post-stop policy restore:
`if (!pendantResumeFollows && mutedBefore == false && isPaused) unmute`.

## class `FlushPhoneFramesStage extends CaptureStage`

Flush buffered phone frames to the WAL/socket before the mic releases.

## class `RecordingMarkStage extends CaptureStage`

`updateRecordingState(state)` — a recording-state mark that rode along
inside a composite body.

## class `DeviceStopTelemetryStage extends CaptureStage`

Teardown-only tail of `stopStreamDeviceRecording` (before the socket
close): roll, cleanup, WAL finalize, clean-device, stop mark, keepalive.

## class `ProcessConversationStage extends CaptureStage`

`forceProcessingCurrentConversation` plus the in-flight join.

## class `SocketClosedStage extends CaptureStage`

## class `SocketConnectedStage extends CaptureStage`

## class `SocketErrorStage extends CaptureStage`

## class `ReconnectDeviceStage extends CaptureStage`

The reconnect branch of the keep-alive tick.

## class `ReconnectPhoneStage extends CaptureStage`

## class `MicInterruptionStage extends CaptureStage`

## class `RestartLiveMicStage extends CaptureStage`

`_onMicStalled` escalation for the live lane.

## class `RestartBatchMicStage extends CaptureStage`

`_onBatchStalled` watchdog escalation for the batch lane.

## class `ProbeStallStage extends CaptureStage`

`onAppResumed`: soft-rearm the stall clock.

## class `BatchModeStage extends CaptureStage`

`setBatchMode` — returns the accepted bool. [rolledPhoneMode] is the
pre-transition mode of a live phone session that must roll into the new
mode (the reducer commits the new phase before the body runs).

## class `TranscriptionSettingsStage extends CaptureStage`

## class `RecordProfileStage extends CaptureStage`

`onRecordProfileSettingChanged` → `_resetState`.

## class `OnboardingBatchStage extends CaptureStage`

Speech-profile / onboarding batch suspend or restore.

## class `StartPhoneBatchStage extends CaptureStage`

`startPhoneMicBatchForTesting`-equivalent direct batch start.

## class `PolicyWriteOutcome`

Result of a policy write through the port.

## class `NoopCaptureNativeWriterGate implements CaptureNativeWriterGate`

### `setGate(CaptureSource source, bool admitted)`

## class `CaptureEffectPorts`

Every I/O the coordinator may order, one method per primitive; production
wires these to the controller's existing helpers, tests inject fakes.

## class `CaptureReadModel`

The one derived read-model over committed state. Controller getters and the
`liveCaptureDisplayState` inputs read this — never the reducer internals.

## class `CaptureDispatchOutcome`

### `throwIfFailed()`

Propagate a non-absorbed failure to the caller the way the unqueued
implementation would have thrown it.

## class `CaptureStageFailure`

A stage converts a start/teardown failure into its legacy visible path and
returns this marker instead of throwing: the transition still fails closed
in state, while the caller sees the historical non-throwing completion.

## class `CaptureTransition`

## class `CaptureCoordinator`

### `dispatch(CaptureEvent event)`

Serialized FIFO admission. Awaits the event's full effect list, so the
returned outcome only exists after the transition is safely committed —
or after it failed closed with the error attached.

### `clearPendingLivenessFailures()`

Lifecycle invalidation is synchronous, so resume cannot sit behind the
stale watchdog event it must retire. Already-issued WAL writes may finish.

### `dispose()`

Deny new dispatches; in-flight effects drain on their own.

### `_pump()`

### `_run(CaptureEvent event)`

### `deferReconnectForCall()`

### `_commit(CaptureCoordinatorState next)`

### `_foldMintedId(CaptureCoordinatorState working, _MintedRecordingId minted, String? accountId)`

### `_execute(CaptureEffect effect) => switch (effect)`

## class `_MintedRecordingId`

## Functions

### `_parsePhase(Object? value)`

### `_parseSource(Object? value)`

### `_parseTransport(Object? value)`

### `_parseSuspendReason(Object? value)`

### `_parseDeviceType(Object? value)`

### `_parseDeviceTypeRequired(Object? value)`

### `_parseString(Object? value, String field)`

### `_parseBool(Object? value, String field)`

### `transitionCapture(CaptureCoordinatorState state, CaptureEvent event, CaptureEnvironment env)`

### `_reducePhoneStart(CaptureCoordinatorState state, PhoneStartRequested event, CaptureEnvironment env)`

### `_pendantResumePhase(CaptureTransport mode, bool wasPaused) => switch ((mode, wasPaused))`

### `_reducePhoneStop(CaptureCoordinatorState state, PhoneStopRequested event)`

### `_reduceFinish(CaptureCoordinatorState state)`

### `_reducePause(CaptureCoordinatorState state, CaptureEnvironment env)`

### `_reduceResume(CaptureCoordinatorState state, CaptureEnvironment env)`

### `_refreshPendantSuspensionDevice(List<SuspendedCapture> suspended, ConnectedDevice connected)`

### `_withPendantWasPaused(List<SuspendedCapture> suspended, bool wasPaused)`

### `_reduceOfflineMuteToggle(CaptureCoordinatorState state, CaptureEnvironment env)`

### `_reduceDeviceStop(CaptureCoordinatorState state, DeviceStopRequested event)`

### `_reduceDeviceUpdated(CaptureCoordinatorState state, DeviceUpdated event, CaptureEnvironment env)`

### `_reduceDeviceResume(CaptureCoordinatorState state, CaptureEnvironment env)`

### `_reduceCall(CaptureCoordinatorState state, CaptureEnvironment env)`

### `_reduceMicInterruption(CaptureCoordinatorState state, MicInterruptionChanged event)`

### `_livenessFailureIsCurrent(CaptureCoordinatorState state, CaptureLivenessFailure event, CaptureEnvironment env)`

### `_reduceMicStalled(CaptureCoordinatorState state)`

### `_reduceAppForegrounded(CaptureCoordinatorState state)`

### `_reduceKeepAlive(CaptureCoordinatorState state, KeepAliveTick event, CaptureEnvironment env)`

### `_reduceBatchMode(CaptureCoordinatorState state, BatchModeSetRequested event, CaptureEnvironment env)`

### `_reducePhoneBatchStart(CaptureCoordinatorState state, PhoneBatchStartRequested event)`

### `_reduceLaunchRecovery(CaptureCoordinatorState state, LaunchRecovery event, CaptureEnvironment env)`
