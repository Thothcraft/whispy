# `capture_controller.dart`

<small>`services/capture/capture_controller.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_controller.dart)</small>

## enum `_VoiceCommandTrigger`

### `_reportCaptureEnd(CaptureEndSignal? signal)`

### `installMobileStandardBatch(MobileStandardBatch lane)`

### `_walMayHoldOnlyInMemory(HeldPendantFrame frame)`

Local-preview custody probe: true unless the safety WAL reports this
frame strictly durable (on disk, index saved, current generation).

### `installLivePreview(LivePreviewController preview)`

### `resumeAfterSilence()`

### `onChargingStarted()`

Charging wakes capture only when the timer paused it; manual mute wins.

### `retryLocalTranscription()`

### `addMetricsListener()`

Call this in initState of a widget that needs BLE/WS metrics

### `removeMetricsListener()`

Call this in dispose of a widget that uses BLE/WS metrics

### `setMetricsAppActive(bool active)`

### `_hasMissingPerson(List<TranscriptSegment> segments)`

Check if any segment has a personId not in local cache.
Uses Set difference for O(N+M) complexity instead of O(N*M).

### `onOverflowChanged()`

### `_recoverCaptureRestoreMarkers().catchError((Object e)`

### `_setCaptureForegroundRequired(bool required)`

### `_onMicInterruption(bool began)`

### `_micInterruptionBody(bool began)`

### `_restartPhoneMicRecording()`

### `_resumeMicRecording()`

### `_syncCaptureHealthTimer(CaptureCoordinatorState? state)`

### `_syncCalendarGapTimer()`

### `_checkCalendarCaptureGap()`

### `_checkCaptureLiveness()`

### `_onMicStalled()`

### `_micStalledBody()`

### `onAppLifecycleChanged(AppLifecycleState state)`

Foreground return hook for phone-mic capture (#4706).

Native `appBecameActive` owns dead-engine rebuild. Dart only soft-rearms
the stall clock so suspended timers don't false-trigger stop→start (which
would race native recovery and restart a healthy session).

### `_invalidateLivenessObservations()`

### `onAppResumed()`

### `_probeStallBody()`

### `updateExternalActions(CaptureExternalActions? actions)`

Called from the proxy provider on every upstream notify (conversations,
chat, people, usage). Only an actual change of the backing actions is a
capture state change; re-notifying here would rebuild every capture
listener, and DeviceProvider after it, on each chat token or list refresh.
Called from the proxy provider on every upstream notify (conversations,
chat, people, usage). Only an actual change of the backing actions is a
capture state change; re-notifying here would rebuild every capture
listener, and DeviceProvider after it, on each chat token or list refresh.

### `_getConversationSourceFromDevice()`

### `toggleOfflineMute()`

Mute/unmute Transcribe Later capture. The native writer drops packets while
muted and resumes into the same recording; the card timer freezes meanwhile.

### `_setCaptureMuted(bool muted)`

The shared policy is the admission authority for Dart and native sinks.
Persistence completion acknowledges the durable intent, not OS teardown.

### `_admitsCapture(int revision)`

### `startNewOfflineRecording()`

Manually finalize the current recording and start a fresh one. The native
writer cuts on the next packet; the timer resets immediately for feedback.

### `_onOfflineRecordingFinalized(String _)`

### `retryFailedSessionWalUploads()`

Deliberate retry for session WALs the live-capture indicator reports as
failed: each call resets that WAL's auto-retry budget and reuses the same
single-recording upload path as the sync pages' "Failed — tap Retry".
WALs that cannot succeed again (corrupted, out of recovery window) are
left alone — `syncWal` would only re-spend the verdict. Uploads run one
at a time with a repaint after each, so the indicator tracks progress
even when nothing else in the session is notifying.

### `_syncReconnectGraceTimer(CaptureCoordinatorState state)`

### `_writePhoneRestoreMarker(bool mutedBefore)`

Persisted while a phone recording is live, so a process death mid-recording (or mid-pause)
cannot leave the next launch muted: startup restores the policy the recording began from.

### `_clearPhoneRestoreMarker()`

### `finishCaptureWithOutcome()`

Finish through the coordinator and return that exact Process Now answer, with why it has no
conversation when it has none (transport, not found, empty). Throws [StateError] when this
finish made no request (a phone Transcribe Later recording).

### `reconnectRecordingPendant()`

A reader's Reconnect from a capture surface (Live Activity, Home, the
device page): one disconnect-and-reconnect of the recording pendant
through the shared managed path — the same recovery the wedge monitor's
own retry uses. Native capture health sees the fresh link as a new
generation and re-verifies it; this never loops and never spends the
native recovery budget's own radio work.

While one reconnect runs, later taps wait on it instead of tearing the
link down a second time ([pendantReconnectInFlight]). The reader's own
choices win over the action: a capture they paused (or a call holds) and
a pendant they disconnected themselves are not revived from here — a
forced reconnect would clear the manual-disconnect choice.

### `_managedPendantReconnect(String deviceId)`

The production reconnect: the shared managed recovery, held back when the
device service says this pendant is not ours to reconnect (the reader
disconnected it), so the reader's manual-disconnect choice survives.

### `_setIngressAuthorized(bool authorized)`

### `_onIngressHealthChanged()`

### `markConversationForStarring()`

### `unmarkConversationForStarring()`

### `_captureSessionIsCurrent(CaptureSessionToken? token)`

### `_rollCaptureSession(String identity)`

### `setHasTranscripts(bool value)`

### `setConversationCreating(bool value)`

### `_recordingDevicePreservingNormalizedType(BtDevice? device)`

### `_updateRecordingDeviceBody(BtDevice? device)`

### `_endOfflineSession()`

### `onRecordProfileSettingChanged()`

### `supportsTranscribeLater(DeviceType? type)`

### `setBatchMode(bool enabled)`

### `_applyLimitlessRealtimeSuppression(bool suppressed)`

### `suspendBatchModeForOnboarding()`

### `restoreBatchModeAfterOnboarding()`

### `_suspendBatchForOnboardingBody()`

### `_restoreBatchAfterOnboardingBody()`

### `onTranscriptionSettingsChanged()`

Called when transcription settings are changed (e.g., custom STT provider)
This resets the socket connection to use the new configuration

### `_transcriptionSettingsChangedBody()`

### `_releaseStaleTranscriptionSocket(TranscriptSegmentSocketService socket)`

### `_beginWedgeSession(TranscriptSegmentSocketService socket)`

### `_isHardwareCaptureSocket(TranscriptSegmentSocketService socket)`

### `_isOmiButtonActionsDevice(BtDevice? device)`

Whether this device honors the Omi button actions preference. Identity is
capability-normalized: BtDevice.getDeviceInfo() reclassifies image-stream
hardware as DeviceType.openglass, and DeviceProvider pushes that normalized
paired device into updateRecordingDevice after connect — so the device type
alone is authoritative here and advertising names are never inspected.

### `processVoiceCommandBytesForTesting(String deviceId, List<List<int>> data)`

### `_startVoiceCommandTimeout(String deviceId)`

### `cancelActiveVoiceSession()`

### `cancelTutorialOwnedVoiceSession()`

Cancel a voice session only if the tutorial started it.

Tapping Start then exiting during step 0 never starts a voice session, so
a pre-existing Omi command must be left alone.

### `addVoiceCommandBytesForTesting(List<int> payload)`

### `streamButton(String deviceId)`

### `handleButtonEventForTesting(String deviceId, int buttonState)`

### `_handleButtonEvent(String deviceId, int buttonState)`

### `streamDeviceRecording().then((_)`

### `resumeDeviceRecording().then((_)`

### `pauseDeviceRecording().then((_)`

### `_checkLocalPreviewGate(BleAudioCodec codec)`

A per-session gate flipped while admitted: this socket streams like any
other from now on, so the preview hides and today's cloud view returns.

### `_sendPendantToSocket(HeldPendantFrame frame)`

### `_resetState()`

### `_getAudioCodec(String deviceId)`

### `_playSpeakerHaptic(String deviceId, int level)`

### `_ensureDeviceSocketConnection()`

### `_sessionGeolocationDiffersFromSocket())`

### `_initiateDeviceAudioStreaming()`

### `_stopLimitlessCustomLiveWatch()`

### `_refreshLimitlessCustomLiveWatch()`

### `isCurrent()`

### `_saveNativeBleStreamConfig(BtDevice device, BleAudioCodec codec)`

### `_nativeBleAudioTarget(BtDevice device)`

### `_reconcileNativeBackgroundStreamingPolicy()`

### `setBackgroundModeEnabled(bool requested)`

Enable or disable Background Mode through CaptureProvider so the provider
can validate against the actual native BLE route before committing prefs.

Returns `true` if the change was accepted, `false` if rejected (e.g. no
connected device or the device lacks a native BLE audio route).

When disabling: clears `backgroundModeEnabled`, `nativeBleStreamingEnabled`,
and `nativeBleForegroundReady`. It keeps `nativeBleStreamConfig` only when
batch mode is still enabled and the current device has a valid native route,
because native batch writers use the same config for offline capture.

When enabling with no concrete device or no native route: rejects the
change and leaves all prefs false / removes stale config.

When enabling with a valid route: sets global opt-in and enables effective
native streaming only when batch mode is off.

### `_initiateDevicePhotoStreaming()`

### `clearTranscripts()`

### `clearUserData()`

### `_startMetricsTracking()`

### `_stopMetricsTracking()`

### `calculateMetricsForTesting()`

### `_installIngressByteObserver()`

### `_clearIngressByteObserver()`

### `dispose()`

### `updateRecordingState(RecordingState state)`

### `_writePhoneBatchGeolocationPreference(Geolocation? geolocation)`

### `_capturePhoneBatchSessionLocation(int batchGeneration)`

### `_clearSessionLocation()`

### `finishCapture()`

Finish the live capture: the one stop for the live page and the Home button. A phone
recording is stopped and processed before a pendant it took over from resumes, so the
processing request reaches the phone's conversation, not the pendant's next one.

### `_convertCallSuspensionBody()`

### `_onOmiCallStateChanged()`

### `_onBatchStalled()`

Batch liveness watchdog escalation: the native progress feed went silent, so
tear the session down and start a fresh one. Never routes through the Live
restart path (_restartPhoneMicRecording), which assumes a socket/WAL.

### `_batchStalledBody()`

### `_onBatchCaptureError(String code, String message)`

### `onClosed([int? closeCode])`

### `_socketClosedBody(int? closeCode)`

### `debugArmVoiceCommandTimeout(String deviceId)`

### `_startKeepAliveServices()`

### `_now().subtract(const Duration(seconds: 15)).isBefore(_keepAliveLastExecutedAt!))`

### `_refreshRejectedAuthToken()`

Close code 4001 is the server saying the presented token is expired.

It is the only authority on that: the local expiry copy and the device
clock can both call a dead token valid, which is how #11694's clients
re-presented a three-day-expired token every ~15s indefinitely. Refresh
before the next attempt so the reconnect carries a new credential.

### `_reconnectPhoneCaptureBody()`

### `reconnectActiveCaptureForTesting()`

### `onError(Object err)`

### `_socketErrorBody(Object err)`

### `onConnected()`

### `_socketConnectedBody()`

### `refreshInProgressConversations()`

### `_scheduleExclusionReconcileRefresh()`

### `_startInProgressConversationRefresh()`

### `_stopInProgressConversationRefresh()`

### `_refreshInProgressConversationTick()`

### `_drainNativeBleTranscriptMessages()`

### `_handleNativeBleTranscriptMessage(String message)`

### `onIgnoredVoiceRestored(String conversationId, int speakerId)`

Settings > Ignored Voices restoration signal for a live capture.

Restoring a voice removes the ignored-voice marker and the rejection
receipt server-side but intentionally writes no positive label, so no
later snapshot can satisfy the manual-positive retirement condition in
[applyInProgressConversation] — without this signal the local exclusion
would keep blanking the voice and suppressing its suggestions until the
conversation changes. Retire the local exclusion for this conversation so
the voice is undecided again (unlabeled, eligible for prompts).

### `onMessageEventReceived(MessageEvent event)`

### `unawaited(phone.recordCaptureCommitted(event).catchError((Object _)`

### `forceProcessingCurrentConversation()`

### `_bindSafetyWalRecordingSession()`

Bind newly captured safety copies to the source recording before any conversation closes.

### `_processConversationCreated(ServerConversation? conversation, List<ServerMessage> messages)`

### `_sessionConversationSource()`

### `_onProcessProducedNoConversation(ProcessAbsence absence)`

### `_handleLastConvoEvent(String memoryId)`

### `_handleTranslationEvent(List<TranscriptSegment> translatedSegments)`

### `_handleSegmentsDeletedEvent(SegmentsDeletedEvent event)`

### `excludeSpeakerFromConversation(int speakerId, List<String> segmentIds)`

### `_excludeMediaSpeaker(String conversationId, List<String> segmentIds)`

### `onSegmentReceived(List<TranscriptSegment> newSegments)`

### `onConnectionStateChanged(bool isConnected)`

### `_handleFreemiumThresholdReached(FreemiumThresholdReachedEvent event)`

Handle freemium threshold reached: Notify user based on required action

### `resetFreemiumThresholdState()`

Reset freemium threshold state (e.g., when credits reset or on new session)

### `checkCreditsAndResetThresholdIfNeeded()`

Check if credits were restored and reset threshold state

### `setIsWalSupported(bool value)`

### `_readDeviceMute()`

### `_writeDeviceMute(bool muted)`

### `pauseCapture()`

Pause whichever source is live. The live page, the Home capture card and the quick actions
all call this, so the rule for what a pause does lives in one place.

### `_flushPhoneFrames()`

Writes the phone source's buffered tail to the WAL and, when connected, the socket.

### `_dispatchLogged(CaptureEvent event)`

### `_processConversationBody()`

## class `_TranscriptionSocketSkipped implements Exception`
