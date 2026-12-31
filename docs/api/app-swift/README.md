# macOS desktop (Swift) — API reference

The native macOS app under `desktop/macos/Desktop/Sources/`.

## Architecture overview

The native macOS desktop app is a SwiftPM executable (no Xcode project)
incrementally splitting into library targets. It is the richest client: local
audio capture, screen activity (Rewind), on-device inference, and the agent
runtime.

Major areas under `Sources/`:

- **`MainWindow/`, `Chat/`, `Onboarding/`** — the user interface.
- **`Rewind/`** — screen-activity capture, OCR, and the lossless sync pipeline.
- **`OmiWAL`** — the write-ahead log backing offline-first capture.
- **`OmiTheme`, `OmiSupport`** — shared design system and runtime helpers.
- **`APIClient*`** — the typed client for the cloud backend and edge brain.
- **`LocalInference/`** — on-device Apple Foundation Models / ONNX inference.
- **`SiriIntegration/`** — App Intents (compiled only with Swift ≥ 6.4).
- **`Resources/Companion/`** — the packaged edge workspace.

The desktop shares its Python backend with the mobile apps — see the
[backend reference](api/backend/README.md).

**1067 modules · 4598 classes/types · 110 public functions**

## Modules

### `APIClient+AuthPolicy.swift/`

- [`APIClient+AuthPolicy.swift`](api/app-swift/APIClient+AuthPolicy_swift.md) — 2 classes/types, 0 functions

### `APIClient+Flags.swift/`

- [`APIClient+Flags.swift`](api/app-swift/APIClient+Flags_swift.md) — 1 classes/types, 0 functions

### `APIClient+GoogleCalendarGrant.swift/`

- [`APIClient+GoogleCalendarGrant.swift`](api/app-swift/APIClient+GoogleCalendarGrant_swift.md) — 10 classes/types, 0 functions

### `APIClient.swift/`

- [`APIClient.swift`](api/app-swift/APIClient_swift.md) — 29 classes/types, 1 functions

### `APIKeyService.swift/`

- [`APIKeyService.swift`](api/app-swift/APIKeyService_swift.md) — 5 classes/types, 0 functions

### `AccountCutover/`

- [`AccountCutover/APIClient+AccountCutover.swift`](api/app-swift/AccountCutover_APIClient+AccountCutover_swift.md) — 1 classes/types, 0 functions
- [`AccountCutover/AccountCutoverBlockingOverlay.swift`](api/app-swift/AccountCutover_AccountCutoverBlockingOverlay_swift.md) — 1 classes/types, 0 functions
- [`AccountCutover/AccountCutoverControl.swift`](api/app-swift/AccountCutover_AccountCutoverControl_swift.md) — 11 classes/types, 0 functions
- [`AccountCutover/DesktopHomeSignedInStartup.swift`](api/app-swift/AccountCutover_DesktopHomeSignedInStartup_swift.md) — 1 classes/types, 0 functions

### `Analytics/`

- [`Analytics/AnalyticsManager+QuestionOrigin.swift`](api/app-swift/Analytics_AnalyticsManager+QuestionOrigin_swift.md) — 3 classes/types, 0 functions
- [`Analytics/AnalyticsManager+Questions.swift`](api/app-swift/Analytics_AnalyticsManager+Questions_swift.md) — 3 classes/types, 0 functions
- [`Analytics/AnalyticsManager+Search.swift`](api/app-swift/Analytics_AnalyticsManager+Search_swift.md) — 1 classes/types, 0 functions
- [`Analytics/SearchAnalytics.swift`](api/app-swift/Analytics_SearchAnalytics_swift.md) — 2 classes/types, 0 functions

### `AnalyticsManager+ConversationProcessing.swift/`

- [`AnalyticsManager+ConversationProcessing.swift`](api/app-swift/AnalyticsManager+ConversationProcessing_swift.md) — 1 classes/types, 0 functions

### `AnalyticsManager.swift/`

- [`AnalyticsManager.swift`](api/app-swift/AnalyticsManager_swift.md) — 4 classes/types, 0 functions

### `AppBuild.swift/`

- [`AppBuild.swift`](api/app-swift/AppBuild_swift.md) — 3 classes/types, 0 functions

### `AppState/`

- [`AppState/AppServicesCoordinator.swift`](api/app-swift/AppState_AppServicesCoordinator_swift.md) — 1 classes/types, 0 functions
- [`AppState/AppState+CaptureDeviceManagement.swift`](api/app-swift/AppState_AppState+CaptureDeviceManagement_swift.md) — 1 classes/types, 0 functions
- [`AppState/AppState+DataLoading.swift`](api/app-swift/AppState_AppState+DataLoading_swift.md) — 5 classes/types, 0 functions
- [`AppState/AppState+DictationMicSuppression.swift`](api/app-swift/AppState_AppState+DictationMicSuppression_swift.md) — 2 classes/types, 0 functions
- [`AppState/AppState+Environment.swift`](api/app-swift/AppState_AppState+Environment_swift.md) — 1 classes/types, 0 functions
- [`AppState/AppState+FinishedRecordingLifecycle.swift`](api/app-swift/AppState_AppState+FinishedRecordingLifecycle_swift.md) — 1 classes/types, 0 functions
- [`AppState/AppState+ListenEvents.swift`](api/app-swift/AppState_AppState+ListenEvents_swift.md) — 4 classes/types, 0 functions
- [`AppState/AppState+MeetingBoundaries.swift`](api/app-swift/AppState_AppState+MeetingBoundaries_swift.md) — 1 classes/types, 0 functions
- [`AppState/AppState+MeetingGatePause.swift`](api/app-swift/AppState_AppState+MeetingGatePause_swift.md) — 1 classes/types, 0 functions
- [`AppState/AppState+MicrophoneCaptureArming.swift`](api/app-swift/AppState_AppState+MicrophoneCaptureArming_swift.md) — 1 classes/types, 0 functions
- [`AppState/AppState+Permissions.swift`](api/app-swift/AppState_AppState+Permissions_swift.md) — 9 classes/types, 0 functions
- [`AppState/AppState+SilentMicDiagnostics.swift`](api/app-swift/AppState_AppState+SilentMicDiagnostics_swift.md) — 1 classes/types, 0 functions
- [`AppState/AppState+SystemActions.swift`](api/app-swift/AppState_AppState+SystemActions_swift.md) — 4 classes/types, 1 functions
- [`AppState/AppState+Transcription.swift`](api/app-swift/AppState_AppState+Transcription_swift.md) — 1 classes/types, 0 functions
- [`AppState/AppState+TrialPaywall.swift`](api/app-swift/AppState_AppState+TrialPaywall_swift.md) — 1 classes/types, 0 functions
- [`AppState/ArmedCaptureRecoveryPolicy.swift`](api/app-swift/AppState_ArmedCaptureRecoveryPolicy_swift.md) — 6 classes/types, 0 functions
- [`AppState/ArmedMicrophoneRecoveryCoordinator.swift`](api/app-swift/AppState_ArmedMicrophoneRecoveryCoordinator_swift.md) — 6 classes/types, 0 functions
- [`AppState/CaptureAttemptOutcomeTelemetry.swift`](api/app-swift/AppState_CaptureAttemptOutcomeTelemetry_swift.md) — 5 classes/types, 0 functions
- [`AppState/ListenClientState.swift`](api/app-swift/AppState_ListenClientState_swift.md) — 3 classes/types, 1 functions
- [`AppState/LocalTranscriptionDuplicatePolicy.swift`](api/app-swift/AppState_LocalTranscriptionDuplicatePolicy_swift.md) — 2 classes/types, 0 functions
- [`AppState/MeetingConversationBoundaryPolicy.swift`](api/app-swift/AppState_MeetingConversationBoundaryPolicy_swift.md) — 3 classes/types, 0 functions
- [`AppState/MeetingSessionResumePolicy.swift`](api/app-swift/AppState_MeetingSessionResumePolicy_swift.md) — 1 classes/types, 0 functions
- [`AppState/STTLanguageCapability.swift`](api/app-swift/AppState_STTLanguageCapability_swift.md) — 3 classes/types, 0 functions
- [`AppState/STTSessionState.swift`](api/app-swift/AppState_STTSessionState_swift.md) — 3 classes/types, 0 functions
- [`AppState/SharedCaptureSilentMicRecoveryPolicy.swift`](api/app-swift/AppState_SharedCaptureSilentMicRecoveryPolicy_swift.md) — 9 classes/types, 0 functions
- [`AppState/SilentMicDiagnostics.swift`](api/app-swift/AppState_SilentMicDiagnostics_swift.md) — 9 classes/types, 0 functions
- [`AppState/SleepCaptureRearmPolicy.swift`](api/app-swift/AppState_SleepCaptureRearmPolicy_swift.md) — 4 classes/types, 0 functions

### `AppState.swift/`

- [`AppState.swift`](api/app-swift/AppState_swift.md) — 10 classes/types, 0 functions

### `AppleNotesReaderService.swift/`

- [`AppleNotesReaderService.swift`](api/app-swift/AppleNotesReaderService_swift.md) — 6 classes/types, 0 functions

### `Audio/`

- [`Audio/AudioCodecDecoder.swift`](api/app-swift/Audio_AudioCodecDecoder_swift.md) — 8 classes/types, 0 functions
- [`Audio/AudioSourceManager.swift`](api/app-swift/Audio_AudioSourceManager_swift.md) — 4 classes/types, 0 functions
- [`Audio/BleAudioProcessor.swift`](api/app-swift/Audio_BleAudioProcessor_swift.md) — 5 classes/types, 0 functions
- [`Audio/BleAudioService.swift`](api/app-swift/Audio_BleAudioService_swift.md) — 3 classes/types, 0 functions
- [`Audio/CallAppAudioDailyLedger.swift`](api/app-swift/Audio_CallAppAudioDailyLedger_swift.md) — 1 classes/types, 0 functions
- [`Audio/CallAppAudioSummaryTelemetry.swift`](api/app-swift/Audio_CallAppAudioSummaryTelemetry_swift.md) — 5 classes/types, 0 functions
- [`Audio/CallAppReleasePolicy.swift`](api/app-swift/Audio_CallAppReleasePolicy_swift.md) — 1 classes/types, 0 functions
- [`Audio/CallAudioSessionTracker.swift`](api/app-swift/Audio_CallAudioSessionTracker_swift.md) — 2 classes/types, 0 functions
- [`Audio/CallAudioSnapshot.swift`](api/app-swift/Audio_CallAudioSnapshot_swift.md) — 5 classes/types, 0 functions
- [`Audio/CaptureAudioTimeline.swift`](api/app-swift/Audio_CaptureAudioTimeline_swift.md) — 1 classes/types, 0 functions
- [`Audio/CaptureStreamActivity.swift`](api/app-swift/Audio_CaptureStreamActivity_swift.md) — 1 classes/types, 0 functions
- [`Audio/DictationMicSuppression.swift`](api/app-swift/Audio_DictationMicSuppression_swift.md) — 6 classes/types, 0 functions
- [`Audio/MeetingCallObservation.swift`](api/app-swift/Audio_MeetingCallObservation_swift.md) — 2 classes/types, 0 functions
- [`Audio/PreferredMicrophoneReconnect.swift`](api/app-swift/Audio_PreferredMicrophoneReconnect_swift.md) — 2 classes/types, 0 functions

### `AudioCaptureService.swift/`

- [`AudioCaptureService.swift`](api/app-swift/AudioCaptureService_swift.md) — 5 classes/types, 0 functions

### `AudioLevelMonitor.swift/`

- [`AudioLevelMonitor.swift`](api/app-swift/AudioLevelMonitor_swift.md) — 1 classes/types, 0 functions

### `AudioMixer.swift/`

- [`AudioMixer.swift`](api/app-swift/AudioMixer_swift.md) — 2 classes/types, 0 functions

### `Auth/`

- [`Auth/AuthOwnerTransition.swift`](api/app-swift/Auth_AuthOwnerTransition_swift.md) — 1 classes/types, 0 functions
- [`Auth/AuthSessionAttemptFence.swift`](api/app-swift/Auth_AuthSessionAttemptFence_swift.md) — 2 classes/types, 0 functions
- [`Auth/AuthStorageCanary.swift`](api/app-swift/Auth_AuthStorageCanary_swift.md) — 3 classes/types, 0 functions
- [`Auth/DesktopDeveloperSecretStore.swift`](api/app-swift/Auth_DesktopDeveloperSecretStore_swift.md) — 1 classes/types, 0 functions
- [`Auth/FirebaseAuthAvailability.swift`](api/app-swift/Auth_FirebaseAuthAvailability_swift.md) — 2 classes/types, 0 functions
- [`Auth/OAuthLoopbackCallbackServer.swift`](api/app-swift/Auth_OAuthLoopbackCallbackServer_swift.md) — 3 classes/types, 0 functions
- [`Auth/SessionRecoveryView.swift`](api/app-swift/Auth_SessionRecoveryView_swift.md) — 1 classes/types, 0 functions

### `AuthService.swift/`

- [`AuthService.swift`](api/app-swift/AuthService_swift.md) — 8 classes/types, 2 functions

### `AuthSessionCoordinator.swift/`

- [`AuthSessionCoordinator.swift`](api/app-swift/AuthSessionCoordinator_swift.md) — 6 classes/types, 0 functions

### `Automation/`

- [`Automation/AXAttributeCasting.swift`](api/app-swift/Automation_AXAttributeCasting_swift.md) — 1 classes/types, 0 functions
- [`Automation/AccessibilityProcessBoundary.swift`](api/app-swift/Automation_AccessibilityProcessBoundary_swift.md) — 1 classes/types, 0 functions
- [`Automation/DesktopAutomationActionEffect.swift`](api/app-swift/Automation_DesktopAutomationActionEffect_swift.md) — 1 classes/types, 0 functions
- [`Automation/DesktopAutomationActivationActions.swift`](api/app-swift/Automation_DesktopAutomationActivationActions_swift.md) — 1 classes/types, 0 functions
- [`Automation/DesktopAutomationAskOmiActions.swift`](api/app-swift/Automation_DesktopAutomationAskOmiActions_swift.md) — 3 classes/types, 0 functions
- [`Automation/DesktopAutomationCaptureRecoveryActions.swift`](api/app-swift/Automation_DesktopAutomationCaptureRecoveryActions_swift.md) — 2 classes/types, 0 functions
- [`Automation/DesktopAutomationConversationRecordingActions.swift`](api/app-swift/Automation_DesktopAutomationConversationRecordingActions_swift.md) — 1 classes/types, 0 functions
- [`Automation/DesktopAutomationFirstUsePopupActions.swift`](api/app-swift/Automation_DesktopAutomationFirstUsePopupActions_swift.md) — 1 classes/types, 0 functions
- [`Automation/DesktopAutomationHomeStageActions.swift`](api/app-swift/Automation_DesktopAutomationHomeStageActions_swift.md) — 1 classes/types, 0 functions
- [`Automation/DesktopAutomationItemLinkActions.swift`](api/app-swift/Automation_DesktopAutomationItemLinkActions_swift.md) — 1 classes/types, 0 functions
- [`Automation/DesktopAutomationPTTRecoveryActions.swift`](api/app-swift/Automation_DesktopAutomationPTTRecoveryActions_swift.md) — 1 classes/types, 0 functions
- [`Automation/DesktopAutomationPassiveWindowActions.swift`](api/app-swift/Automation_DesktopAutomationPassiveWindowActions_swift.md) — 1 classes/types, 0 functions
- [`Automation/DesktopAutomationPresentationCoordinator.swift`](api/app-swift/Automation_DesktopAutomationPresentationCoordinator_swift.md) — 12 classes/types, 0 functions
- [`Automation/DesktopBuildIdentity.swift`](api/app-swift/Automation_DesktopBuildIdentity_swift.md) — 3 classes/types, 0 functions
- [`Automation/MemoryReviewFixture.swift`](api/app-swift/Automation_MemoryReviewFixture_swift.md) — 7 classes/types, 0 functions

### `BYOKValidator.swift/`

- [`BYOKValidator.swift`](api/app-swift/BYOKValidator_swift.md) — 2 classes/types, 0 functions

### `Bluetooth/`

- [`Bluetooth/BluetoothManager.swift`](api/app-swift/Bluetooth_BluetoothManager_swift.md) — 5 classes/types, 0 functions
- [`Bluetooth/BtDevice.swift`](api/app-swift/Bluetooth_BtDevice_swift.md) — 4 classes/types, 0 functions
- [`Bluetooth/DeviceType.swift`](api/app-swift/Bluetooth_DeviceType_swift.md) — 4 classes/types, 0 functions
- [`Bluetooth/DeviceUUIDs.swift`](api/app-swift/Bluetooth_DeviceUUIDs_swift.md) — 14 classes/types, 0 functions
- [`Bluetooth/WifiSyncTypes.swift`](api/app-swift/Bluetooth_WifiSyncTypes_swift.md) — 4 classes/types, 0 functions

### `Bluetooth/Connections/`

- [`Bluetooth/Connections/BeeDeviceConnection.swift`](api/app-swift/Bluetooth_Connections_BeeDeviceConnection_swift.md) — 1 classes/types, 0 functions
- [`Bluetooth/Connections/DeviceConnection.swift`](api/app-swift/Bluetooth_Connections_DeviceConnection_swift.md) — 6 classes/types, 0 functions
- [`Bluetooth/Connections/DeviceConnectionFactory.swift`](api/app-swift/Bluetooth_Connections_DeviceConnectionFactory_swift.md) — 1 classes/types, 0 functions
- [`Bluetooth/Connections/FieldyDeviceConnection.swift`](api/app-swift/Bluetooth_Connections_FieldyDeviceConnection_swift.md) — 1 classes/types, 0 functions
- [`Bluetooth/Connections/FrameDeviceConnection.swift`](api/app-swift/Bluetooth_Connections_FrameDeviceConnection_swift.md) — 1 classes/types, 0 functions
- [`Bluetooth/Connections/FriendPendantConnection.swift`](api/app-swift/Bluetooth_Connections_FriendPendantConnection_swift.md) — 1 classes/types, 0 functions
- [`Bluetooth/Connections/LimitlessDeviceConnection.swift`](api/app-swift/Bluetooth_Connections_LimitlessDeviceConnection_swift.md) — 3 classes/types, 0 functions
- [`Bluetooth/Connections/OmiDeviceConnection.swift`](api/app-swift/Bluetooth_Connections_OmiDeviceConnection_swift.md) — 1 classes/types, 0 functions
- [`Bluetooth/Connections/PlaudDeviceConnection.swift`](api/app-swift/Bluetooth_Connections_PlaudDeviceConnection_swift.md) — 1 classes/types, 0 functions

### `Bluetooth/Session/`

- [`Bluetooth/Session/BluetoothConnectionLease.swift`](api/app-swift/Bluetooth_Session_BluetoothConnectionLease_swift.md) — 4 classes/types, 0 functions
- [`Bluetooth/Session/DeviceAudioStreamController.swift`](api/app-swift/Bluetooth_Session_DeviceAudioStreamController_swift.md) — 1 classes/types, 0 functions
- [`Bluetooth/Session/DeviceCommandQueue.swift`](api/app-swift/Bluetooth_Session_DeviceCommandQueue_swift.md) — 2 classes/types, 0 functions
- [`Bluetooth/Session/DeviceOperationBroker.swift`](api/app-swift/Bluetooth_Session_DeviceOperationBroker_swift.md) — 7 classes/types, 0 functions
- [`Bluetooth/Session/DeviceSessionCoordinator.swift`](api/app-swift/Bluetooth_Session_DeviceSessionCoordinator_swift.md) — 8 classes/types, 0 functions

### `Bluetooth/Transports/`

- [`Bluetooth/Transports/BLEPhysicalDriver.swift`](api/app-swift/Bluetooth_Transports_BLEPhysicalDriver_swift.md) — 2 classes/types, 0 functions
- [`Bluetooth/Transports/BleTransport.swift`](api/app-swift/Bluetooth_Transports_BleTransport_swift.md) — 2 classes/types, 3 functions
- [`Bluetooth/Transports/DeviceTransport.swift`](api/app-swift/Bluetooth_Transports_DeviceTransport_swift.md) — 4 classes/types, 0 functions

### `BrowserAutomationTarget.swift/`

- [`BrowserAutomationTarget.swift`](api/app-swift/BrowserAutomationTarget_swift.md) — 3 classes/types, 0 functions

### `BrowserExtensionSetup.swift/`

- [`BrowserExtensionSetup.swift`](api/app-swift/BrowserExtensionSetup_swift.md) — 2 classes/types, 0 functions

### `BrowserGoogleSession.swift/`

- [`BrowserGoogleSession.swift`](api/app-swift/BrowserGoogleSession_swift.md) — 4 classes/types, 0 functions

### `BundleEnvironment.swift/`

- [`BundleEnvironment.swift`](api/app-swift/BundleEnvironment_swift.md) — 1 classes/types, 0 functions

### `BundleExtension.swift/`

- [`BundleExtension.swift`](api/app-swift/BundleExtension_swift.md) — 1 classes/types, 0 functions

### `CalendarMeetingContext/`

- [`CalendarMeetingContext/DerivedDataEgressPolicy.swift`](api/app-swift/CalendarMeetingContext_DerivedDataEgressPolicy_swift.md) — 6 classes/types, 0 functions
- [`CalendarMeetingContext/MeetingMemoryBrief.swift`](api/app-swift/CalendarMeetingContext_MeetingMemoryBrief_swift.md) — 6 classes/types, 0 functions
- [`CalendarMeetingContext/OnDeviceMeetingIdentityService.swift`](api/app-swift/CalendarMeetingContext_OnDeviceMeetingIdentityService_swift.md) — 8 classes/types, 0 functions
- [`CalendarMeetingContext/SystemCalendarMeetingContextService.swift`](api/app-swift/CalendarMeetingContext_SystemCalendarMeetingContextService_swift.md) — 11 classes/types, 0 functions

### `CalendarReaderService.swift/`

- [`CalendarReaderService.swift`](api/app-swift/CalendarReaderService_swift.md) — 9 classes/types, 0 functions

### `CaptureRefactor/`

- [`CaptureRefactor/AppState+SpeakerEvidence.swift`](api/app-swift/CaptureRefactor_AppState+SpeakerEvidence_swift.md) — 1 classes/types, 0 functions
- [`CaptureRefactor/ClientRefactorFlags.swift`](api/app-swift/CaptureRefactor_ClientRefactorFlags_swift.md) — 3 classes/types, 1 functions
- [`CaptureRefactor/LegacySegmentCompaction.swift`](api/app-swift/CaptureRefactor_LegacySegmentCompaction_swift.md) — 1 classes/types, 0 functions
- [`CaptureRefactor/MeetingBoundaryEvidence.swift`](api/app-swift/CaptureRefactor_MeetingBoundaryEvidence_swift.md) — 5 classes/types, 0 functions
- [`CaptureRefactor/SegmentContinuationUpload.swift`](api/app-swift/CaptureRefactor_SegmentContinuationUpload_swift.md) — 4 classes/types, 0 functions
- [`CaptureRefactor/TranscriptionStorage+SpeakerLabels.swift`](api/app-swift/CaptureRefactor_TranscriptionStorage+SpeakerLabels_swift.md) — 1 classes/types, 0 functions

### `Chat/`

- [`Chat/APIClient+HigherModel.swift`](api/app-swift/Chat_APIClient+HigherModel_swift.md) — 1 classes/types, 0 functions
- [`Chat/APIClient+KernelJournal.swift`](api/app-swift/Chat_APIClient+KernelJournal_swift.md) — 10 classes/types, 0 functions
- [`Chat/AgentArtifactProjection.swift`](api/app-swift/Chat_AgentArtifactProjection_swift.md) — 6 classes/types, 0 functions
- [`Chat/AgentArtifactRetention.swift`](api/app-swift/Chat_AgentArtifactRetention_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentBridge+ChatFirst.swift`](api/app-swift/Chat_AgentBridge+ChatFirst_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentBridge.swift`](api/app-swift/Chat_AgentBridge_swift.md) — 24 classes/types, 0 functions
- [`Chat/AgentClient.swift`](api/app-swift/Chat_AgentClient_swift.md) — 4 classes/types, 0 functions
- [`Chat/AgentCompletionVoiceDelivery.swift`](api/app-swift/Chat_AgentCompletionVoiceDelivery_swift.md) — 2 classes/types, 0 functions
- [`Chat/AgentContextAdmissionGate.swift`](api/app-swift/Chat_AgentContextAdmissionGate_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentContextRevision.swift`](api/app-swift/Chat_AgentContextRevision_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentControlService.swift`](api/app-swift/Chat_AgentControlService_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentErrorClassifier.swift`](api/app-swift/Chat_AgentErrorClassifier_swift.md) — 3 classes/types, 0 functions
- [`Chat/AgentFailureTranscriptFormatter.swift`](api/app-swift/Chat_AgentFailureTranscriptFormatter_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentLifecycleDisplayProjection.swift`](api/app-swift/Chat_AgentLifecycleDisplayProjection_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentLifecycleTranscriptProjection.swift`](api/app-swift/Chat_AgentLifecycleTranscriptProjection_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentModelCredentials.swift`](api/app-swift/Chat_AgentModelCredentials_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentQueryResult.swift`](api/app-swift/Chat_AgentQueryResult_swift.md) — 3 classes/types, 0 functions
- [`Chat/AgentRuntimeBridgeLifecycle.swift`](api/app-swift/Chat_AgentRuntimeBridgeLifecycle_swift.md) — 5 classes/types, 0 functions
- [`Chat/AgentRuntimeCredentialPolicy.swift`](api/app-swift/Chat_AgentRuntimeCredentialPolicy_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentRuntimeFailure.swift`](api/app-swift/Chat_AgentRuntimeFailure_swift.md) — 3 classes/types, 0 functions
- [`Chat/AgentRuntimeJournalContracts.swift`](api/app-swift/Chat_AgentRuntimeJournalContracts_swift.md) — 2 classes/types, 0 functions
- [`Chat/AgentRuntimeMessageKind.swift`](api/app-swift/Chat_AgentRuntimeMessageKind_swift.md) — 2 classes/types, 0 functions
- [`Chat/AgentRuntimePayload.swift`](api/app-swift/Chat_AgentRuntimePayload_swift.md) — 5 classes/types, 0 functions
- [`Chat/AgentRuntimeProcess+BackendRouting.swift`](api/app-swift/Chat_AgentRuntimeProcess+BackendRouting_swift.md) — 1 classes/types, 0 functions
- [`Chat/AgentRuntimeProcess+ChatFirstJournal.swift`](api/app-swift/Chat_AgentRuntimeProcess+ChatFirstJournal_swift.md) — 5 classes/types, 0 functions
- [`Chat/AgentRuntimeProcess.swift`](api/app-swift/Chat_AgentRuntimeProcess_swift.md) — 13 classes/types, 4 functions
- [`Chat/AgentRuntimeStatusStore.swift`](api/app-swift/Chat_AgentRuntimeStatusStore_swift.md) — 5 classes/types, 0 functions
- [`Chat/AuthorizedToolExecution.swift`](api/app-swift/Chat_AuthorizedToolExecution_swift.md) — 6 classes/types, 0 functions
- [`Chat/ChatAppContext.swift`](api/app-swift/Chat_ChatAppContext_swift.md) — 1 classes/types, 0 functions
- [`Chat/ChatAttachment.swift`](api/app-swift/Chat_ChatAttachment_swift.md) — 2 classes/types, 0 functions
- [`Chat/ChatAttachmentEvidence.swift`](api/app-swift/Chat_ChatAttachmentEvidence_swift.md) — 1 classes/types, 0 functions
- [`Chat/ChatAttachmentOnlySend.swift`](api/app-swift/Chat_ChatAttachmentOnlySend_swift.md) — 1 classes/types, 0 functions
- [`Chat/ChatCitation.swift`](api/app-swift/Chat_ChatCitation_swift.md) — 8 classes/types, 0 functions
- [`Chat/ChatComposerDraft.swift`](api/app-swift/Chat_ChatComposerDraft_swift.md) — 1 classes/types, 0 functions
- [`Chat/ChatComposerReference.swift`](api/app-swift/Chat_ChatComposerReference_swift.md) — 3 classes/types, 0 functions
- [`Chat/ChatContentBlockCodec.swift`](api/app-swift/Chat_ChatContentBlockCodec_swift.md) — 3 classes/types, 0 functions
- [`Chat/ChatContinuityInvariants.swift`](api/app-swift/Chat_ChatContinuityInvariants_swift.md) — 2 classes/types, 0 functions
- [`Chat/ChatDraftStore.swift`](api/app-swift/Chat_ChatDraftStore_swift.md) — 2 classes/types, 0 functions
- [`Chat/ChatErrorState.swift`](api/app-swift/Chat_ChatErrorState_swift.md) — 5 classes/types, 0 functions
- [`Chat/ChatFeedbackReason.swift`](api/app-swift/Chat_ChatFeedbackReason_swift.md) — 1 classes/types, 0 functions
- [`Chat/ChatFirstAnalytics.swift`](api/app-swift/Chat_ChatFirstAnalytics_swift.md) — 15 classes/types, 0 functions
- [`Chat/ChatFirstBlockValidation.swift`](api/app-swift/Chat_ChatFirstBlockValidation_swift.md) — 4 classes/types, 0 functions
- [`Chat/ChatFirstCapabilityProjection.swift`](api/app-swift/Chat_ChatFirstCapabilityProjection_swift.md) — 1 classes/types, 0 functions
- [`Chat/ChatFirstDeferralOutboxDriver.swift`](api/app-swift/Chat_ChatFirstDeferralOutboxDriver_swift.md) — 10 classes/types, 0 functions
- [`Chat/ChatFirstPromptMaterializationDriver.swift`](api/app-swift/Chat_ChatFirstPromptMaterializationDriver_swift.md) — 28 classes/types, 0 functions
- [`Chat/ChatFollowUpTail.swift`](api/app-swift/Chat_ChatFollowUpTail_swift.md) — 1 classes/types, 0 functions
- [`Chat/ChatMessageRatingPersistence.swift`](api/app-swift/Chat_ChatMessageRatingPersistence_swift.md) — 3 classes/types, 0 functions
- [`Chat/ChatOmiMark.swift`](api/app-swift/Chat_ChatOmiMark_swift.md) — 10 classes/types, 0 functions
- [`Chat/ChatPrompts.swift`](api/app-swift/Chat_ChatPrompts_swift.md) — 2 classes/types, 0 functions
- [`Chat/ChatQueryTelemetry.swift`](api/app-swift/Chat_ChatQueryTelemetry_swift.md) — 14 classes/types, 1 functions
- [`Chat/ChatResource.swift`](api/app-swift/Chat_ChatResource_swift.md) — 8 classes/types, 0 functions
- [`Chat/ChatStreamingBuffer.swift`](api/app-swift/Chat_ChatStreamingBuffer_swift.md) — 4 classes/types, 0 functions
- [`Chat/ChatTurnFailureNotice.swift`](api/app-swift/Chat_ChatTurnFailureNotice_swift.md) — 1 classes/types, 0 functions
- [`Chat/ChatTurnLifecycle.swift`](api/app-swift/Chat_ChatTurnLifecycle_swift.md) — 8 classes/types, 0 functions
- [`Chat/ChatVideoSampler.swift`](api/app-swift/Chat_ChatVideoSampler_swift.md) — 4 classes/types, 0 functions
- [`Chat/ClaudeAuthSheet.swift`](api/app-swift/Chat_ClaudeAuthSheet_swift.md) — 1 classes/types, 0 functions
- [`Chat/CompletionDeltaPolicy.swift`](api/app-swift/Chat_CompletionDeltaPolicy_swift.md) — 1 classes/types, 0 functions
- [`Chat/ConversationEvidence.swift`](api/app-swift/Chat_ConversationEvidence_swift.md) — 6 classes/types, 0 functions
- [`Chat/DesktopCapabilityRegistry.swift`](api/app-swift/Chat_DesktopCapabilityRegistry_swift.md) — 1 classes/types, 0 functions
- [`Chat/DesktopChatTimestampFormat.swift`](api/app-swift/Chat_DesktopChatTimestampFormat_swift.md) — 2 classes/types, 0 functions
- [`Chat/DesktopCoordinatorService.swift`](api/app-swift/Chat_DesktopCoordinatorService_swift.md) — 21 classes/types, 0 functions
- [`Chat/ExtensionCatalog.swift`](api/app-swift/Chat_ExtensionCatalog_swift.md) — 7 classes/types, 0 functions
- [`Chat/ExtensionCatalogService.swift`](api/app-swift/Chat_ExtensionCatalogService_swift.md) — 3 classes/types, 0 functions
- [`Chat/ExtensionInstallSession.swift`](api/app-swift/Chat_ExtensionInstallSession_swift.md) — 2 classes/types, 0 functions
- [`Chat/ExternalSurfaceRunAuthority.swift`](api/app-swift/Chat_ExternalSurfaceRunAuthority_swift.md) — 7 classes/types, 0 functions
- [`Chat/FollowUpChip.swift`](api/app-swift/Chat_FollowUpChip_swift.md) — 3 classes/types, 0 functions
- [`Chat/KernelJournalBackendSyncDriver.swift`](api/app-swift/Chat_KernelJournalBackendSyncDriver_swift.md) — 10 classes/types, 0 functions
- [`Chat/KernelJournalEventHub.swift`](api/app-swift/Chat_KernelJournalEventHub_swift.md) — 1 classes/types, 0 functions
- [`Chat/KernelTurnJournal.swift`](api/app-swift/Chat_KernelTurnJournal_swift.md) — 10 classes/types, 0 functions
- [`Chat/KernelTurnProjection.swift`](api/app-swift/Chat_KernelTurnProjection_swift.md) — 6 classes/types, 0 functions
- [`Chat/LocalExtensionQAStorage.swift`](api/app-swift/Chat_LocalExtensionQAStorage_swift.md) — 1 classes/types, 0 functions
- [`Chat/LocalMcpStore+OAuth.swift`](api/app-swift/Chat_LocalMcpStore+OAuth_swift.md) — 5 classes/types, 0 functions
- [`Chat/LocalMcpStore.swift`](api/app-swift/Chat_LocalMcpStore_swift.md) — 4 classes/types, 0 functions
- [`Chat/LocalSkillsStore.swift`](api/app-swift/Chat_LocalSkillsStore_swift.md) — 3 classes/types, 0 functions
- [`Chat/McpServerProbe.swift`](api/app-swift/Chat_McpServerProbe_swift.md) — 3 classes/types, 0 functions
- [`Chat/MessageMetadata.swift`](api/app-swift/Chat_MessageMetadata_swift.md) — 2 classes/types, 0 functions
- [`Chat/NegativeFeedbackRemediationFeature.swift`](api/app-swift/Chat_NegativeFeedbackRemediationFeature_swift.md) — 1 classes/types, 0 functions
- [`Chat/PasteboardAttachmentStaging.swift`](api/app-swift/Chat_PasteboardAttachmentStaging_swift.md) — 1 classes/types, 0 functions
- [`Chat/ProductKnowledgeBase.swift`](api/app-swift/Chat_ProductKnowledgeBase_swift.md) — 3 classes/types, 0 functions
- [`Chat/RewindFrameLoader.swift`](api/app-swift/Chat_RewindFrameLoader_swift.md) — 3 classes/types, 0 functions
- [`Chat/RuntimeOwnerIdentity.swift`](api/app-swift/Chat_RuntimeOwnerIdentity_swift.md) — 5 classes/types, 6 functions
- [`Chat/SQLQueryResultProjection.swift`](api/app-swift/Chat_SQLQueryResultProjection_swift.md) — 1 classes/types, 0 functions
- [`Chat/ScreenContextFallbackPolicy.swift`](api/app-swift/Chat_ScreenContextFallbackPolicy_swift.md) — 3 classes/types, 0 functions
- [`Chat/ScreenContextTelemetry.swift`](api/app-swift/Chat_ScreenContextTelemetry_swift.md) — 11 classes/types, 0 functions
- [`Chat/StallDetector.swift`](api/app-swift/Chat_StallDetector_swift.md) — 4 classes/types, 0 functions
- [`Chat/StallThresholds.swift`](api/app-swift/Chat_StallThresholds_swift.md) — 1 classes/types, 0 functions
- [`Chat/TypingIndicator.swift`](api/app-swift/Chat_TypingIndicator_swift.md) — 3 classes/types, 0 functions
- [`Chat/WritingToolsFix.swift`](api/app-swift/Chat_WritingToolsFix_swift.md) — 1 classes/types, 0 functions

### `ClientDeviceService.swift/`

- [`ClientDeviceService.swift`](api/app-swift/ClientDeviceService_swift.md) — 2 classes/types, 0 functions

### `CloudConnectorFormAutomation.swift/`

- [`CloudConnectorFormAutomation.swift`](api/app-swift/CloudConnectorFormAutomation_swift.md) — 5 classes/types, 0 functions

### `CloudConnectorGuidanceOverlay.swift/`

- [`CloudConnectorGuidanceOverlay.swift`](api/app-swift/CloudConnectorGuidanceOverlay_swift.md) — 6 classes/types, 3 functions

### `ConcurrencySendable.swift/`

- [`ConcurrencySendable.swift`](api/app-swift/ConcurrencySendable_swift.md) — 35 classes/types, 0 functions

### `ConferencingApps.swift/`

- [`ConferencingApps.swift`](api/app-swift/ConferencingApps_swift.md) — 1 classes/types, 0 functions

### `ConnectorBrandIcon.swift/`

- [`ConnectorBrandIcon.swift`](api/app-swift/ConnectorBrandIcon_swift.md) — 3 classes/types, 0 functions

### `ConversationFinalizationService.swift/`

- [`ConversationFinalizationService.swift`](api/app-swift/ConversationFinalizationService_swift.md) — 8 classes/types, 0 functions

### `ConversationProcessingProgress.swift/`

- [`ConversationProcessingProgress.swift`](api/app-swift/ConversationProcessingProgress_swift.md) — 2 classes/types, 0 functions

### `ConversationReconciliationPolicy.swift/`

- [`ConversationReconciliationPolicy.swift`](api/app-swift/ConversationReconciliationPolicy_swift.md) — 3 classes/types, 0 functions

### `CredentialHealthManager.swift/`

- [`CredentialHealthManager.swift`](api/app-swift/CredentialHealthManager_swift.md) — 7 classes/types, 0 functions

### `DefaultsKey.swift/`

- [`DefaultsKey.swift`](api/app-swift/DefaultsKey_swift.md) — 3 classes/types, 0 functions

### `DesktopAutomationBridge+ChatFirst.swift/`

- [`DesktopAutomationBridge+ChatFirst.swift`](api/app-swift/DesktopAutomationBridge+ChatFirst_swift.md) — 5 classes/types, 0 functions

### `DesktopAutomationBridge+GlassTransparency.swift/`

- [`DesktopAutomationBridge+GlassTransparency.swift`](api/app-swift/DesktopAutomationBridge+GlassTransparency_swift.md) — 1 classes/types, 0 functions

### `DesktopAutomationBridge+Notifications.swift/`

- [`DesktopAutomationBridge+Notifications.swift`](api/app-swift/DesktopAutomationBridge+Notifications_swift.md) — 1 classes/types, 0 functions

### `DesktopAutomationBridge+RatingPrompt.swift/`

- [`DesktopAutomationBridge+RatingPrompt.swift`](api/app-swift/DesktopAutomationBridge+RatingPrompt_swift.md) — 1 classes/types, 0 functions

### `DesktopAutomationBridge+RealtimeHub.swift/`

- [`DesktopAutomationBridge+RealtimeHub.swift`](api/app-swift/DesktopAutomationBridge+RealtimeHub_swift.md) — 1 classes/types, 0 functions

### `DesktopAutomationBridge+RemotePrompts.swift/`

- [`DesktopAutomationBridge+RemotePrompts.swift`](api/app-swift/DesktopAutomationBridge+RemotePrompts_swift.md) — 1 classes/types, 0 functions

### `DesktopAutomationBridge+ResponseContext.swift/`

- [`DesktopAutomationBridge+ResponseContext.swift`](api/app-swift/DesktopAutomationBridge+ResponseContext_swift.md) — 1 classes/types, 0 functions

### `DesktopAutomationBridge.swift/`

- [`DesktopAutomationBridge.swift`](api/app-swift/DesktopAutomationBridge_swift.md) — 24 classes/types, 4 functions

### `DesktopAutomationOpenOmiShortcutQA.swift/`

- [`DesktopAutomationOpenOmiShortcutQA.swift`](api/app-swift/DesktopAutomationOpenOmiShortcutQA_swift.md) — 1 classes/types, 0 functions

### `DesktopBackendEnvironment.swift/`

- [`DesktopBackendEnvironment.swift`](api/app-swift/DesktopBackendEnvironment_swift.md) — 1 classes/types, 0 functions

### `DesktopDiagnosticsManager.swift/`

- [`DesktopDiagnosticsManager.swift`](api/app-swift/DesktopDiagnosticsManager_swift.md) — 7 classes/types, 0 functions

### `DesktopKeychainStore.swift/`

- [`DesktopKeychainStore.swift`](api/app-swift/DesktopKeychainStore_swift.md) — 4 classes/types, 0 functions

### `DesktopLogPrivacy.swift/`

- [`DesktopLogPrivacy.swift`](api/app-swift/DesktopLogPrivacy_swift.md) — 2 classes/types, 0 functions

### `DesktopUpdatePolicyManager.swift/`

- [`DesktopUpdatePolicyManager.swift`](api/app-swift/DesktopUpdatePolicyManager_swift.md) — 3 classes/types, 0 functions

### `Diagnostics/`

- [`Diagnostics/DesktopStressDiagnostics.swift`](api/app-swift/Diagnostics_DesktopStressDiagnostics_swift.md) — 7 classes/types, 0 functions
- [`Diagnostics/PermissionsSnapshot.swift`](api/app-swift/Diagnostics_PermissionsSnapshot_swift.md) — 1 classes/types, 0 functions

### `FeedbackView.swift/`

- [`FeedbackView.swift`](api/app-swift/FeedbackView_swift.md) — 3 classes/types, 1 functions

### `FileIndexing/`

- [`FileIndexing/FileIndexScanPolicy.swift`](api/app-swift/FileIndexing_FileIndexScanPolicy_swift.md) — 3 classes/types, 0 functions
- [`FileIndexing/FileIndexerService.swift`](api/app-swift/FileIndexing_FileIndexerService_swift.md) — 2 classes/types, 0 functions
- [`FileIndexing/FileIndexingView.swift`](api/app-swift/FileIndexing_FileIndexingView_swift.md) — 2 classes/types, 0 functions
- [`FileIndexing/IndexedFileRecord.swift`](api/app-swift/FileIndexing_IndexedFileRecord_swift.md) — 4 classes/types, 0 functions
- [`FileIndexing/KnowledgeGraphRecord.swift`](api/app-swift/FileIndexing_KnowledgeGraphRecord_swift.md) — 2 classes/types, 0 functions
- [`FileIndexing/KnowledgeGraphStorage.swift`](api/app-swift/FileIndexing_KnowledgeGraphStorage_swift.md) — 1 classes/types, 0 functions
- [`FileIndexing/OnboardingLoadingAnimation.swift`](api/app-swift/FileIndexing_OnboardingLoadingAnimation_swift.md) — 1 classes/types, 0 functions

### `FloatingControlBar/`

- [`FloatingControlBar/AIResponseView.swift`](api/app-swift/FloatingControlBar_AIResponseView_swift.md) — 4 classes/types, 0 functions
- [`FloatingControlBar/AboutUserCard.swift`](api/app-swift/FloatingControlBar_AboutUserCard_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/AgentPill.swift`](api/app-swift/FloatingControlBar_AgentPill_swift.md) — 10 classes/types, 0 functions
- [`FloatingControlBar/AgentProviderLogoMark.swift`](api/app-swift/FloatingControlBar_AgentProviderLogoMark_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/AssistantVoiceStore.swift`](api/app-swift/FloatingControlBar_AssistantVoiceStore_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/CursorScreenTracker.swift`](api/app-swift/FloatingControlBar_CursorScreenTracker_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/DelayedActionScheduler.swift`](api/app-swift/FloatingControlBar_DelayedActionScheduler_swift.md) — 3 classes/types, 1 functions
- [`FloatingControlBar/DraggableAreaView.swift`](api/app-swift/FloatingControlBar_DraggableAreaView_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/FloatingBackgroundModifier.swift`](api/app-swift/FloatingControlBar_FloatingBackgroundModifier_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarAdviceDelivery.swift`](api/app-swift/FloatingControlBar_FloatingBarAdviceDelivery_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarLaunchPolicy.swift`](api/app-swift/FloatingControlBar_FloatingBarLaunchPolicy_swift.md) — 8 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarMenuBarItem.swift`](api/app-swift/FloatingControlBar_FloatingBarMenuBarItem_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarMotion.swift`](api/app-swift/FloatingControlBar_FloatingBarMotion_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarMouseInterception.swift`](api/app-swift/FloatingControlBar_FloatingBarMouseInterception_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarNotchTransition.swift`](api/app-swift/FloatingControlBar_FloatingBarNotchTransition_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarNoticePolicy.swift`](api/app-swift/FloatingControlBar_FloatingBarNoticePolicy_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarNotificationCardLead.swift`](api/app-swift/FloatingControlBar_FloatingBarNotificationCardLead_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarNotificationJournalCopy.swift`](api/app-swift/FloatingControlBar_FloatingBarNotificationJournalCopy_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarPresentation.swift`](api/app-swift/FloatingControlBar_FloatingBarPresentation_swift.md) — 5 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarSurfaceFloor.swift`](api/app-swift/FloatingControlBar_FloatingBarSurfaceFloor_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarUsageLimiter.swift`](api/app-swift/FloatingControlBar_FloatingBarUsageLimiter_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarVoicePlaybackService+ProgressiveTTS.swift`](api/app-swift/FloatingControlBar_FloatingBarVoicePlaybackService+ProgressiveTTS_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/FloatingBarVoicePlaybackService.swift`](api/app-swift/FloatingControlBar_FloatingBarVoicePlaybackService_swift.md) — 10 classes/types, 0 functions
- [`FloatingControlBar/FloatingControlBarGeometry.swift`](api/app-swift/FloatingControlBar_FloatingControlBarGeometry_swift.md) — 5 classes/types, 0 functions
- [`FloatingControlBar/FloatingControlBarManager+RealtimeStreamingJournal.swift`](api/app-swift/FloatingControlBar_FloatingControlBarManager+RealtimeStreamingJournal_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/FloatingControlBarReceiptCard.swift`](api/app-swift/FloatingControlBar_FloatingControlBarReceiptCard_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/FloatingControlBarState.swift`](api/app-swift/FloatingControlBar_FloatingControlBarState_swift.md) — 16 classes/types, 0 functions
- [`FloatingControlBar/FloatingControlBarView.swift`](api/app-swift/FloatingControlBar_FloatingControlBarView_swift.md) — 5 classes/types, 3 functions
- [`FloatingControlBar/FloatingControlBarWindow.swift`](api/app-swift/FloatingControlBar_FloatingControlBarWindow_swift.md) — 9 classes/types, 0 functions
- [`FloatingControlBar/GlobalShortcutManager.swift`](api/app-swift/FloatingControlBar_GlobalShortcutManager_swift.md) — 4 classes/types, 0 functions
- [`FloatingControlBar/HandsFreeRequestScope.swift`](api/app-swift/FloatingControlBar_HandsFreeRequestScope_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/LegacyReplyTokenSanitizer.swift`](api/app-swift/FloatingControlBar_LegacyReplyTokenSanitizer_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/LegacyVoiceJournalImporter.swift`](api/app-swift/FloatingControlBar_LegacyVoiceJournalImporter_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/MeetingSummaryShareActions.swift`](api/app-swift/FloatingControlBar_MeetingSummaryShareActions_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/NetworkReachability.swift`](api/app-swift/FloatingControlBar_NetworkReachability_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/NotchCardVoiceDelivery.swift`](api/app-swift/FloatingControlBar_NotchCardVoiceDelivery_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/NotchDismissButton.swift`](api/app-swift/FloatingControlBar_NotchDismissButton_swift.md) — 2 classes/types, 1 functions
- [`FloatingControlBar/NotchGlassChrome.swift`](api/app-swift/FloatingControlBar_NotchGlassChrome_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/NotchMomentsCoordinator.swift`](api/app-swift/FloatingControlBar_NotchMomentsCoordinator_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/NotchSystemControlsView.swift`](api/app-swift/FloatingControlBar_NotchSystemControlsView_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/NotchVoiceMorphMark.swift`](api/app-swift/FloatingControlBar_NotchVoiceMorphMark_swift.md) — 8 classes/types, 0 functions
- [`FloatingControlBar/NotificationDisplayTimer.swift`](api/app-swift/FloatingControlBar_NotificationDisplayTimer_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/PTTAttemptLifecycleRecorder.swift`](api/app-swift/FloatingControlBar_PTTAttemptLifecycleRecorder_swift.md) — 14 classes/types, 0 functions
- [`FloatingControlBar/PTTCaptureReadinessPolicy.swift`](api/app-swift/FloatingControlBar_PTTCaptureReadinessPolicy_swift.md) — 5 classes/types, 0 functions
- [`FloatingControlBar/PTTContextVocabularyProvider.swift`](api/app-swift/FloatingControlBar_PTTContextVocabularyProvider_swift.md) — 5 classes/types, 0 functions
- [`FloatingControlBar/PTTLanguageIdentifier.swift`](api/app-swift/FloatingControlBar_PTTLanguageIdentifier_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/ProactiveTaskExecute.swift`](api/app-swift/FloatingControlBar_ProactiveTaskExecute_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/ProgressiveMP3Player.swift`](api/app-swift/FloatingControlBar_ProgressiveMP3Player_swift.md) — 2 classes/types, 1 functions
- [`FloatingControlBar/ProgressiveTTSPlaybackPipeline.swift`](api/app-swift/FloatingControlBar_ProgressiveTTSPlaybackPipeline_swift.md) — 4 classes/types, 0 functions
- [`FloatingControlBar/PushToTalkButtonTrigger.swift`](api/app-swift/FloatingControlBar_PushToTalkButtonTrigger_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/PushToTalkManager+InputDeviceRouting.swift`](api/app-swift/FloatingControlBar_PushToTalkManager+InputDeviceRouting_swift.md) — 5 classes/types, 4 functions
- [`FloatingControlBar/PushToTalkManager+OwnerBoundaryTestSupport.swift`](api/app-swift/FloatingControlBar_PushToTalkManager+OwnerBoundaryTestSupport_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/PushToTalkManager.swift`](api/app-swift/FloatingControlBar_PushToTalkManager_swift.md) — 12 classes/types, 5 functions
- [`FloatingControlBar/PushToTalkMicButton.swift`](api/app-swift/FloatingControlBar_PushToTalkMicButton_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RawWebSocket.swift`](api/app-swift/FloatingControlBar_RawWebSocket_swift.md) — 4 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+AgentCompletionContext.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+AgentCompletionContext_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+AssistantVoice.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+AssistantVoice_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+EventAdmission.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+EventAdmission_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+PushToTalk.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+PushToTalk_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+ScreenEvidence.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+ScreenEvidence_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+SessionDelegate.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+SessionDelegate_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+SessionLifecycle.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+SessionLifecycle_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+StreamingJournal.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+StreamingJournal_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+Tools.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+Tools_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+TransportReplacement.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+TransportReplacement_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+VoiceOutput.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+VoiceOutput_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController+WarmRecovery.swift`](api/app-swift/FloatingControlBar_RealtimeHubController+WarmRecovery_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubController.swift`](api/app-swift/FloatingControlBar_RealtimeHubController_swift.md) — 7 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubControllerSupport.swift`](api/app-swift/FloatingControlBar_RealtimeHubControllerSupport_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubInputAdmission.swift`](api/app-swift/FloatingControlBar_RealtimeHubInputAdmission_swift.md) — 14 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubResumeOnceGate.swift`](api/app-swift/FloatingControlBar_RealtimeHubResumeOnceGate_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubSession+TransportTermination.swift`](api/app-swift/FloatingControlBar_RealtimeHubSession+TransportTermination_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubSession.swift`](api/app-swift/FloatingControlBar_RealtimeHubSession_swift.md) — 6 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubSessionPolicies.swift`](api/app-swift/FloatingControlBar_RealtimeHubSessionPolicies_swift.md) — 40 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubSessionTypes.swift`](api/app-swift/FloatingControlBar_RealtimeHubSessionTypes_swift.md) — 8 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubSessionVoiceConfig.swift`](api/app-swift/FloatingControlBar_RealtimeHubSessionVoiceConfig_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubSettings.swift`](api/app-swift/FloatingControlBar_RealtimeHubSettings_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubTestHarness.swift`](api/app-swift/FloatingControlBar_RealtimeHubTestHarness_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubTools.swift`](api/app-swift/FloatingControlBar_RealtimeHubTools_swift.md) — 4 classes/types, 0 functions
- [`FloatingControlBar/RealtimeHubVoicePolicy.swift`](api/app-swift/FloatingControlBar_RealtimeHubVoicePolicy_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeScreenEvidence.swift`](api/app-swift/FloatingControlBar_RealtimeScreenEvidence_swift.md) — 19 classes/types, 0 functions
- [`FloatingControlBar/RealtimeSpawnReceipt.swift`](api/app-swift/FloatingControlBar_RealtimeSpawnReceipt_swift.md) — 4 classes/types, 0 functions
- [`FloatingControlBar/RealtimeToolAuthority.swift`](api/app-swift/FloatingControlBar_RealtimeToolAuthority_swift.md) — 19 classes/types, 0 functions
- [`FloatingControlBar/RealtimeTurnEvidence.swift`](api/app-swift/FloatingControlBar_RealtimeTurnEvidence_swift.md) — 5 classes/types, 0 functions
- [`FloatingControlBar/RealtimeTurnPersistence.swift`](api/app-swift/FloatingControlBar_RealtimeTurnPersistence_swift.md) — 12 classes/types, 0 functions
- [`FloatingControlBar/RealtimeVoiceContextSingleFlight.swift`](api/app-swift/FloatingControlBar_RealtimeVoiceContextSingleFlight_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/RealtimeVoicePhraseAssets.swift`](api/app-swift/FloatingControlBar_RealtimeVoicePhraseAssets_swift.md) — 4 classes/types, 0 functions
- [`FloatingControlBar/ResizeHandleView.swift`](api/app-swift/FloatingControlBar_ResizeHandleView_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/ScreenCaptureManager.swift`](api/app-swift/FloatingControlBar_ScreenCaptureManager_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/ShortcutSettings.swift`](api/app-swift/FloatingControlBar_ShortcutSettings_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/StreamingPCMPlayer.swift`](api/app-swift/FloatingControlBar_StreamingPCMPlayer_swift.md) — 6 classes/types, 0 functions
- [`FloatingControlBar/SystemAudioMuteController.swift`](api/app-swift/FloatingControlBar_SystemAudioMuteController_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/SystemCaptureControls.swift`](api/app-swift/FloatingControlBar_SystemCaptureControls_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/UserInputPresence.swift`](api/app-swift/FloatingControlBar_UserInputPresence_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/VoiceBargeInPolicy.swift`](api/app-swift/FloatingControlBar_VoiceBargeInPolicy_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/VoicePlaybackEchoPolicy.swift`](api/app-swift/FloatingControlBar_VoicePlaybackEchoPolicy_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/VoiceTurnCoordinator.swift`](api/app-swift/FloatingControlBar_VoiceTurnCoordinator_swift.md) — 7 classes/types, 0 functions
- [`FloatingControlBar/VoiceWaveformBars.swift`](api/app-swift/FloatingControlBar_VoiceWaveformBars_swift.md) — 2 classes/types, 0 functions

### `FloatingControlBar/VoiceTyping/`

- [`FloatingControlBar/VoiceTyping/DeadlinedOperation.swift`](api/app-swift/FloatingControlBar_VoiceTyping_DeadlinedOperation_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/DictationFormatter.swift`](api/app-swift/FloatingControlBar_VoiceTyping_DictationFormatter_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/DictationPolisher.swift`](api/app-swift/FloatingControlBar_VoiceTyping_DictationPolisher_swift.md) — 4 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/DictationTranscriber.swift`](api/app-swift/FloatingControlBar_VoiceTyping_DictationTranscriber_swift.md) — 5 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/OfflinePTTQuestionRecovery.swift`](api/app-swift/FloatingControlBar_VoiceTyping_OfflinePTTQuestionRecovery_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/PTTRecoveryActions.swift`](api/app-swift/FloatingControlBar_VoiceTyping_PTTRecoveryActions_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/PTTRoutePolicy.swift`](api/app-swift/FloatingControlBar_VoiceTyping_PTTRoutePolicy_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/TextInsertionSink.swift`](api/app-swift/FloatingControlBar_VoiceTyping_TextInsertionSink_swift.md) — 9 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/VoiceTypeAudioTrim.swift`](api/app-swift/FloatingControlBar_VoiceTyping_VoiceTypeAudioTrim_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/VoiceTypeCommandParser.swift`](api/app-swift/FloatingControlBar_VoiceTyping_VoiceTypeCommandParser_swift.md) — 2 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/VoiceTypeOpeningDecoder.swift`](api/app-swift/FloatingControlBar_VoiceTyping_VoiceTypeOpeningDecoder_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/VoiceTypeSession.swift`](api/app-swift/FloatingControlBar_VoiceTyping_VoiceTypeSession_swift.md) — 3 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/VoiceTypeWakeWordProbeSchedule.swift`](api/app-swift/FloatingControlBar_VoiceTyping_VoiceTypeWakeWordProbeSchedule_swift.md) — 1 classes/types, 0 functions
- [`FloatingControlBar/VoiceTyping/VoiceTypingChatRecordPolicy.swift`](api/app-swift/FloatingControlBar_VoiceTyping_VoiceTypingChatRecordPolicy_swift.md) — 2 classes/types, 0 functions

### `Generated/`

- [`Generated/GeneratedRealtimeTools.swift`](api/app-swift/Generated_GeneratedRealtimeTools_swift.md) — 2 classes/types, 0 functions
- [`Generated/GeneratedToolCapabilities.swift`](api/app-swift/Generated_GeneratedToolCapabilities_swift.md) — 4 classes/types, 0 functions
- [`Generated/GeneratedToolExecutors.swift`](api/app-swift/Generated_GeneratedToolExecutors_swift.md) — 4 classes/types, 0 functions
- [`Generated/OmiApi.generated.swift`](api/app-swift/Generated_OmiApi_generated_swift.md) — 181 classes/types, 0 functions
- [`Generated/OmiToolManifest.generated.swift`](api/app-swift/Generated_OmiToolManifest_generated_swift.md) — 1 classes/types, 0 functions

### `GmailReaderService.swift/`

- [`GmailReaderService.swift`](api/app-swift/GmailReaderService_swift.md) — 8 classes/types, 0 functions

### `HardSecretDetector.swift/`

- [`HardSecretDetector.swift`](api/app-swift/HardSecretDetector_swift.md) — 2 classes/types, 0 functions

### `IntegrationNudges/`

- [`IntegrationNudges/IntegrationConnectOrigin.swift`](api/app-swift/IntegrationNudges_IntegrationConnectOrigin_swift.md) — 1 classes/types, 0 functions
- [`IntegrationNudges/IntegrationConnectionInspector.swift`](api/app-swift/IntegrationNudges_IntegrationConnectionInspector_swift.md) — 1 classes/types, 0 functions
- [`IntegrationNudges/IntegrationNudgeAutomation.swift`](api/app-swift/IntegrationNudges_IntegrationNudgeAutomation_swift.md) — 1 classes/types, 0 functions
- [`IntegrationNudges/IntegrationNudgeCard.swift`](api/app-swift/IntegrationNudges_IntegrationNudgeCard_swift.md) — 1 classes/types, 0 functions
- [`IntegrationNudges/IntegrationNudgeCatalog.swift`](api/app-swift/IntegrationNudges_IntegrationNudgeCatalog_swift.md) — 5 classes/types, 0 functions
- [`IntegrationNudges/IntegrationNudgeCoordinator.swift`](api/app-swift/IntegrationNudges_IntegrationNudgeCoordinator_swift.md) — 3 classes/types, 0 functions
- [`IntegrationNudges/IntegrationNudgeMatcher.swift`](api/app-swift/IntegrationNudges_IntegrationNudgeMatcher_swift.md) — 3 classes/types, 0 functions
- [`IntegrationNudges/IntegrationNudgePolicy.swift`](api/app-swift/IntegrationNudges_IntegrationNudgePolicy_swift.md) — 5 classes/types, 0 functions
- [`IntegrationNudges/IntegrationNudgeStore.swift`](api/app-swift/IntegrationNudges_IntegrationNudgeStore_swift.md) — 1 classes/types, 0 functions
- [`IntegrationNudges/IntegrationNudgeTelemetry.swift`](api/app-swift/IntegrationNudges_IntegrationNudgeTelemetry_swift.md) — 3 classes/types, 0 functions
- [`IntegrationNudges/IntegrationValueSection.swift`](api/app-swift/IntegrationNudges_IntegrationValueSection_swift.md) — 1 classes/types, 0 functions

### `Integrations/`

- [`Integrations/AgentContextSkillInstaller.swift`](api/app-swift/Integrations_AgentContextSkillInstaller_swift.md) — 2 classes/types, 0 functions
- [`Integrations/GmailAccountPickerView.swift`](api/app-swift/Integrations_GmailAccountPickerView_swift.md) — 1 classes/types, 0 functions
- [`Integrations/GmailAccountSelection.swift`](api/app-swift/Integrations_GmailAccountSelection_swift.md) — 4 classes/types, 0 functions
- [`Integrations/IntegrationConnectTelemetry.swift`](api/app-swift/Integrations_IntegrationConnectTelemetry_swift.md) — 3 classes/types, 0 functions

### `LaunchAtLoginManager.swift/`

- [`LaunchAtLoginManager.swift`](api/app-swift/LaunchAtLoginManager_swift.md) — 1 classes/types, 0 functions

### `LiveNotes/`

- [`LiveNotes/LiveNoteModels.swift`](api/app-swift/LiveNotes_LiveNoteModels_swift.md) — 4 classes/types, 0 functions
- [`LiveNotes/LiveNotesAccumulator.swift`](api/app-swift/LiveNotes_LiveNotesAccumulator_swift.md) — 2 classes/types, 0 functions
- [`LiveNotes/LiveNotesMonitor.swift`](api/app-swift/LiveNotes_LiveNotesMonitor_swift.md) — 5 classes/types, 0 functions
- [`LiveNotes/NoteStorage.swift`](api/app-swift/LiveNotes_NoteStorage_swift.md) — 1 classes/types, 0 functions

### `LiveTranscriptMonitor.swift/`

- [`LiveTranscriptMonitor.swift`](api/app-swift/LiveTranscriptMonitor_swift.md) — 1 classes/types, 0 functions

### `LocalAgentAPIServer.swift/`

- [`LocalAgentAPIServer.swift`](api/app-swift/LocalAgentAPIServer_swift.md) — 5 classes/types, 0 functions

### `LocalInference/`

- [`LocalInference/AFMJSONSchemaBridge.swift`](api/app-swift/LocalInference_AFMJSONSchemaBridge_swift.md) — 2 classes/types, 0 functions
- [`LocalInference/AFMLocalInferenceAdapter.swift`](api/app-swift/LocalInference_AFMLocalInferenceAdapter_swift.md) — 8 classes/types, 0 functions
- [`LocalInference/AppleNLContextualEmbeddingEngine.swift`](api/app-swift/LocalInference_AppleNLContextualEmbeddingEngine_swift.md) — 1 classes/types, 1 functions
- [`LocalInference/ClientProcessingContract.swift`](api/app-swift/LocalInference_ClientProcessingContract_swift.md) — 1 classes/types, 0 functions
- [`LocalInference/ConversationChunkSummarizer.swift`](api/app-swift/LocalInference_ConversationChunkSummarizer_swift.md) — 1 classes/types, 0 functions
- [`LocalInference/DeterministicConversationMinimum.swift`](api/app-swift/LocalInference_DeterministicConversationMinimum_swift.md) — 2 classes/types, 0 functions
- [`LocalInference/FreeTierLocalProcessingFlag.swift`](api/app-swift/LocalInference_FreeTierLocalProcessingFlag_swift.md) — 1 classes/types, 0 functions
- [`LocalInference/LocalCapabilityRemoteKill.swift`](api/app-swift/LocalInference_LocalCapabilityRemoteKill_swift.md) — 1 classes/types, 0 functions
- [`LocalInference/LocalEmbeddingBenchmark.swift`](api/app-swift/LocalInference_LocalEmbeddingBenchmark_swift.md) — 6 classes/types, 0 functions
- [`LocalInference/LocalEmbeddingKillSwitches.swift`](api/app-swift/LocalInference_LocalEmbeddingKillSwitches_swift.md) — 1 classes/types, 0 functions
- [`LocalInference/LocalEmbeddingProbeCache.swift`](api/app-swift/LocalInference_LocalEmbeddingProbeCache_swift.md) — 2 classes/types, 0 functions
- [`LocalInference/LocalEmbeddingRuntime.swift`](api/app-swift/LocalInference_LocalEmbeddingRuntime_swift.md) — 3 classes/types, 0 functions
- [`LocalInference/LocalEmbeddingService.swift`](api/app-swift/LocalInference_LocalEmbeddingService_swift.md) — 8 classes/types, 0 functions
- [`LocalInference/LocalInferenceKillSwitches.swift`](api/app-swift/LocalInference_LocalInferenceKillSwitches_swift.md) — 1 classes/types, 0 functions
- [`LocalInference/LocalInferenceRuntime.swift`](api/app-swift/LocalInference_LocalInferenceRuntime_swift.md) — 1 classes/types, 0 functions
- [`LocalInference/LocalInferenceService.swift`](api/app-swift/LocalInference_LocalInferenceService_swift.md) — 11 classes/types, 0 functions
- [`LocalInference/LocalProjectionFinalization.swift`](api/app-swift/LocalInference_LocalProjectionFinalization_swift.md) — 5 classes/types, 0 functions
- [`LocalInference/LocalProjectionStore.swift`](api/app-swift/LocalInference_LocalProjectionStore_swift.md) — 4 classes/types, 0 functions
- [`LocalInference/LocalServerInferenceAdapter.swift`](api/app-swift/LocalInference_LocalServerInferenceAdapter_swift.md) — 13 classes/types, 0 functions
- [`LocalInference/LocalSummaryBenchmark.swift`](api/app-swift/LocalInference_LocalSummaryBenchmark_swift.md) — 4 classes/types, 0 functions
- [`LocalInference/LocalSummaryDraft.swift`](api/app-swift/LocalInference_LocalSummaryDraft_swift.md) — 7 classes/types, 0 functions
- [`LocalInference/ScreenCloudEntitlementService.swift`](api/app-swift/LocalInference_ScreenCloudEntitlementService_swift.md) — 2 classes/types, 0 functions
- [`LocalInference/ScreenEmbeddingPolicy.swift`](api/app-swift/LocalInference_ScreenEmbeddingPolicy_swift.md) — 5 classes/types, 0 functions
- [`LocalInference/TranscriptChunker.swift`](api/app-swift/LocalInference_TranscriptChunker_swift.md) — 3 classes/types, 0 functions
- [`LocalInference/TranscriptHash.swift`](api/app-swift/LocalInference_TranscriptHash_swift.md) — 4 classes/types, 0 functions

### `LocalTranscriptionService.swift/`

- [`LocalTranscriptionService.swift`](api/app-swift/LocalTranscriptionService_swift.md) — 2 classes/types, 1 functions

### `Logger.swift/`

- [`Logger.swift`](api/app-swift/Logger_swift.md) — 5 classes/types, 8 functions

### `MainWindow/`

- [`MainWindow/ActiveDisplay.swift`](api/app-swift/MainWindow_ActiveDisplay_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/AppDelegate+ShellWindowLaunch.swift`](api/app-swift/MainWindow_AppDelegate+ShellWindowLaunch_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/CaptureListeningLogic.swift`](api/app-swift/MainWindow_CaptureListeningLogic_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/ClickThroughView.swift`](api/app-swift/MainWindow_ClickThroughView_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/ConversationDetailAutomationState.swift`](api/app-swift/MainWindow_ConversationDetailAutomationState_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/DesktopAutomationWindowPresentation.swift`](api/app-swift/MainWindow_DesktopAutomationWindowPresentation_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/DesktopHomeView.swift`](api/app-swift/MainWindow_DesktopHomeView_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/DesktopShellPresentationPolicy.swift`](api/app-swift/MainWindow_DesktopShellPresentationPolicy_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/DesktopTopBar.swift`](api/app-swift/MainWindow_DesktopTopBar_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/DesktopUpdateStatusPresentation.swift`](api/app-swift/MainWindow_DesktopUpdateStatusPresentation_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/DesktopWindowLayoutPolicy.swift`](api/app-swift/MainWindow_DesktopWindowLayoutPolicy_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/EdgeCompanion.swift`](api/app-swift/MainWindow_EdgeCompanion_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/EdgeTimelineHome.swift`](api/app-swift/MainWindow_EdgeTimelineHome_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/EscapeKeyHandler.swift`](api/app-swift/MainWindow_EscapeKeyHandler_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/GlassShellChrome.swift`](api/app-swift/MainWindow_GlassShellChrome_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/MainChatNavigationRequest.swift`](api/app-swift/MainWindow_MainChatNavigationRequest_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/MemoryHubDestination.swift`](api/app-swift/MainWindow_MemoryHubDestination_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/MemoryHubPage.swift`](api/app-swift/MainWindow_MemoryHubPage_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/OnboardingOpenerView.swift`](api/app-swift/MainWindow_OnboardingOpenerView_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/PageGlassLane.swift`](api/app-swift/MainWindow_PageGlassLane_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/RewindOnlyView.swift`](api/app-swift/MainWindow_RewindOnlyView_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/ServerPaging.swift`](api/app-swift/MainWindow_ServerPaging_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/SettingsSidebar.swift`](api/app-swift/MainWindow_SettingsSidebar_swift.md) — 8 classes/types, 0 functions
- [`MainWindow/ShellClickThrough.swift`](api/app-swift/MainWindow_ShellClickThrough_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/ShellConfirmationDialog.swift`](api/app-swift/MainWindow_ShellConfirmationDialog_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/ShellModalScrim.swift`](api/app-swift/MainWindow_ShellModalScrim_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/ShellPageKeyboardTarget.swift`](api/app-swift/MainWindow_ShellPageKeyboardTarget_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/ShellSummon.swift`](api/app-swift/MainWindow_ShellSummon_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/ShellWindowChrome.swift`](api/app-swift/MainWindow_ShellWindowChrome_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/ShellWindowLaunchRecoveryPolicy.swift`](api/app-swift/MainWindow_ShellWindowLaunchRecoveryPolicy_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/SidebarNavItem.swift`](api/app-swift/MainWindow_SidebarNavItem_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/SupportLinks.swift`](api/app-swift/MainWindow_SupportLinks_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/TaskSortOrderPlanner.swift`](api/app-swift/MainWindow_TaskSortOrderPlanner_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/TopNavigationDestinations.swift`](api/app-swift/MainWindow_TopNavigationDestinations_swift.md) — 8 classes/types, 0 functions

### `MainWindow/ChatFirst/`

- [`MainWindow/ChatFirst/Blocks/ChatFirstContentBlockViews.swift`](api/app-swift/MainWindow_ChatFirst_Blocks_ChatFirstContentBlockViews_swift.md) — 17 classes/types, 0 functions
- [`MainWindow/ChatFirst/Blocks/ChatFirstRichBlockContext.swift`](api/app-swift/MainWindow_ChatFirst_Blocks_ChatFirstRichBlockContext_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/ChatFirst/Blocks/ChatFirstRichBlockGroupView.swift`](api/app-swift/MainWindow_ChatFirst_Blocks_ChatFirstRichBlockGroupView_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/ChatFirst/CanonicalGoalsStore.swift`](api/app-swift/MainWindow_ChatFirst_CanonicalGoalsStore_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/ChatFirst/CaptureArchiveRepository.swift`](api/app-swift/MainWindow_ChatFirst_CaptureArchiveRepository_swift.md) — 8 classes/types, 0 functions
- [`MainWindow/ChatFirst/CapturePlayback.swift`](api/app-swift/MainWindow_ChatFirst_CapturePlayback_swift.md) — 11 classes/types, 0 functions
- [`MainWindow/ChatFirst/CapturePlaybackAPI.swift`](api/app-swift/MainWindow_ChatFirst_CapturePlaybackAPI_swift.md) — 11 classes/types, 0 functions
- [`MainWindow/ChatFirst/CaptureTranscriptAlignment.swift`](api/app-swift/MainWindow_ChatFirst_CaptureTranscriptAlignment_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/ChatFirst/CaptureTranscriptResync.swift`](api/app-swift/MainWindow_ChatFirst_CaptureTranscriptResync_swift.md) — 12 classes/types, 0 functions
- [`MainWindow/ChatFirst/ChatFirstAutomationRuntime.swift`](api/app-swift/MainWindow_ChatFirst_ChatFirstAutomationRuntime_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/ChatFirst/ChatFirstCaptureLinkPolicy.swift`](api/app-swift/MainWindow_ChatFirst_ChatFirstCaptureLinkPolicy_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/ChatFirst/ChatFirstGoalsPage.swift`](api/app-swift/MainWindow_ChatFirst_ChatFirstGoalsPage_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/ChatFirst/ChatFirstPromptMaterializationCoordinator.swift`](api/app-swift/MainWindow_ChatFirst_ChatFirstPromptMaterializationCoordinator_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/ChatFirst/ChatFirstRoute.swift`](api/app-swift/MainWindow_ChatFirst_ChatFirstRoute_swift.md) — 9 classes/types, 0 functions
- [`MainWindow/ChatFirst/ChatFirstShell.swift`](api/app-swift/MainWindow_ChatFirst_ChatFirstShell_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/ChatFirst/ChatSwitchPerfLog.swift`](api/app-swift/MainWindow_ChatFirst_ChatSwitchPerfLog_swift.md) — 1 classes/types, 2 functions
- [`MainWindow/ChatFirst/ConversationCapturePlaybackSection.swift`](api/app-swift/MainWindow_ChatFirst_ConversationCapturePlaybackSection_swift.md) — 1 classes/types, 0 functions

### `MainWindow/Components/`

- [`MainWindow/Components/AudioLevelWaveformView.swift`](api/app-swift/MainWindow_Components_AudioLevelWaveformView_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/AudioSourceSelector.swift`](api/app-swift/MainWindow_Components_AudioSourceSelector_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/ChatBubble.swift`](api/app-swift/MainWindow_Components_ChatBubble_swift.md) — 18 classes/types, 0 functions
- [`MainWindow/Components/ChatBubbleSupport.swift`](api/app-swift/MainWindow_Components_ChatBubbleSupport_swift.md) — 18 classes/types, 0 functions
- [`MainWindow/Components/ChatBudgetPauseView.swift`](api/app-swift/MainWindow_Components_ChatBudgetPauseView_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/ChatConversationReferencePill.swift`](api/app-swift/MainWindow_Components_ChatConversationReferencePill_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/ChatDraftScope.swift`](api/app-swift/MainWindow_Components_ChatDraftScope_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/ChatFeedbackReasonPicker.swift`](api/app-swift/MainWindow_Components_ChatFeedbackReasonPicker_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/ChatInputView.swift`](api/app-swift/MainWindow_Components_ChatInputView_swift.md) — 10 classes/types, 0 functions
- [`MainWindow/Components/ChatMessagesView.swift`](api/app-swift/MainWindow_Components_ChatMessagesView_swift.md) — 13 classes/types, 0 functions
- [`MainWindow/Components/ChatPromptTimeline.swift`](api/app-swift/MainWindow_Components_ChatPromptTimeline_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/ChatPromptTimelineModel.swift`](api/app-swift/MainWindow_Components_ChatPromptTimelineModel_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/ChatProseRenderCache.swift`](api/app-swift/MainWindow_Components_ChatProseRenderCache_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/ChatQuotaBanner.swift`](api/app-swift/MainWindow_Components_ChatQuotaBanner_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/ChatQuotaBannerView.swift`](api/app-swift/MainWindow_Components_ChatQuotaBannerView_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/ChatRenderLRU.swift`](api/app-swift/MainWindow_Components_ChatRenderLRU_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/ChatScrollBehavior.swift`](api/app-swift/MainWindow_Components_ChatScrollBehavior_swift.md) — 19 classes/types, 0 functions
- [`MainWindow/Components/ChatScrollPositionDetector.swift`](api/app-swift/MainWindow_Components_ChatScrollPositionDetector_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/ChatSelectableProse.swift`](api/app-swift/MainWindow_Components_ChatSelectableProse_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/Components/ChatStreamingRenderProbe.swift`](api/app-swift/MainWindow_Components_ChatStreamingRenderProbe_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/ChatTranscriptGeometry.swift`](api/app-swift/MainWindow_Components_ChatTranscriptGeometry_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/CitationCardView.swift`](api/app-swift/MainWindow_Components_CitationCardView_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/ConversationActionItemRow.swift`](api/app-swift/MainWindow_Components_ConversationActionItemRow_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/Components/ConversationCaptureRecordings.swift`](api/app-swift/MainWindow_Components_ConversationCaptureRecordings_swift.md) — 11 classes/types, 0 functions
- [`MainWindow/Components/ConversationListView.swift`](api/app-swift/MainWindow_Components_ConversationListView_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/ConversationPhotoGallery.swift`](api/app-swift/MainWindow_Components_ConversationPhotoGallery_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/ConversationProcessingBanner.swift`](api/app-swift/MainWindow_Components_ConversationProcessingBanner_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/ConversationRowPrompts.swift`](api/app-swift/MainWindow_Components_ConversationRowPrompts_swift.md) — 2 classes/types, 1 functions
- [`MainWindow/Components/ConversationRowView.swift`](api/app-swift/MainWindow_Components_ConversationRowView_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/ConversationSectionSources.swift`](api/app-swift/MainWindow_Components_ConversationSectionSources_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/ConversationShareLink.swift`](api/app-swift/MainWindow_Components_ConversationShareLink_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/ConversationStatusBadge.swift`](api/app-swift/MainWindow_Components_ConversationStatusBadge_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/ConversationSummarySections.swift`](api/app-swift/MainWindow_Components_ConversationSummarySections_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/Components/DailyTaskCreationSheet.swift`](api/app-swift/MainWindow_Components_DailyTaskCreationSheet_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/DrillInBack.swift`](api/app-swift/MainWindow_Components_DrillInBack_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/FindCommandRouter.swift`](api/app-swift/MainWindow_Components_FindCommandRouter_swift.md) — 5 classes/types, 2 functions
- [`MainWindow/Components/FolderManagementViews.swift`](api/app-swift/MainWindow_Components_FolderManagementViews_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/Components/GlassContentChrome.swift`](api/app-swift/MainWindow_Components_GlassContentChrome_swift.md) — 6 classes/types, 1 functions
- [`MainWindow/Components/GlassPageStates.swift`](api/app-swift/MainWindow_Components_GlassPageStates_swift.md) — 6 classes/types, 1 functions
- [`MainWindow/Components/GoalCelebrationView.swift`](api/app-swift/MainWindow_Components_GoalCelebrationView_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/LiveNameSpeakerSheet.swift`](api/app-swift/MainWindow_Components_LiveNameSpeakerSheet_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/LiveNotesView.swift`](api/app-swift/MainWindow_Components_LiveNotesView_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/LiveTranscriptView.swift`](api/app-swift/MainWindow_Components_LiveTranscriptView_swift.md) — 8 classes/types, 1 functions
- [`MainWindow/Components/NameSpeakerSheet.swift`](api/app-swift/MainWindow_Components_NameSpeakerSheet_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/NavigationControls.swift`](api/app-swift/MainWindow_Components_NavigationControls_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/Components/OmiDateFormat.swift`](api/app-swift/MainWindow_Components_OmiDateFormat_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/OmiIconButton.swift`](api/app-swift/MainWindow_Components_OmiIconButton_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/Components/OmiMarkdown.swift`](api/app-swift/MainWindow_Components_OmiMarkdown_swift.md) — 26 classes/types, 0 functions
- [`MainWindow/Components/OmiMarkdownChatTypography.swift`](api/app-swift/MainWindow_Components_OmiMarkdownChatTypography_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/OmiSearchField.swift`](api/app-swift/MainWindow_Components_OmiSearchField_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/OmiToast.swift`](api/app-swift/MainWindow_Components_OmiToast_swift.md) — 4 classes/types, 1 functions
- [`MainWindow/Components/OwnedRunLoopTimer.swift`](api/app-swift/MainWindow_Components_OwnedRunLoopTimer_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/PageQueryToolbar.swift`](api/app-swift/MainWindow_Components_PageQueryToolbar_swift.md) — 11 classes/types, 0 functions
- [`MainWindow/Components/PointingHandOnHover.swift`](api/app-swift/MainWindow_Components_PointingHandOnHover_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/SpeakerBubbleView.swift`](api/app-swift/MainWindow_Components_SpeakerBubbleView_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/SpeakerLabelFormatter.swift`](api/app-swift/MainWindow_Components_SpeakerLabelFormatter_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/StableChatCardHeader.swift`](api/app-swift/MainWindow_Components_StableChatCardHeader_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/SummaryDocumentProse.swift`](api/app-swift/MainWindow_Components_SummaryDocumentProse_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/TaskChatPanel.swift`](api/app-swift/MainWindow_Components_TaskChatPanel_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Components/TextPromptSheet.swift`](api/app-swift/MainWindow_Components_TextPromptSheet_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/ToolActivityTimelineLayout.swift`](api/app-swift/MainWindow_Components_ToolActivityTimelineLayout_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/Components/TranscriptDetailView.swift`](api/app-swift/MainWindow_Components_TranscriptDetailView_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/TranscriptFindField.swift`](api/app-swift/MainWindow_Components_TranscriptFindField_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Components/TranscriptSearchModel.swift`](api/app-swift/MainWindow_Components_TranscriptSearchModel_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Components/UserFacingErrorPresentation.swift`](api/app-swift/MainWindow_Components_UserFacingErrorPresentation_swift.md) — 2 classes/types, 0 functions

### `MainWindow/Conversations/`

- [`MainWindow/Conversations/AttentionLedgerSection.swift`](api/app-swift/MainWindow_Conversations_AttentionLedgerSection_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Conversations/AttentionLedgerStore.swift`](api/app-swift/MainWindow_Conversations_AttentionLedgerStore_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/Conversations/ConversationDeleteOutcome.swift`](api/app-swift/MainWindow_Conversations_ConversationDeleteOutcome_swift.md) — 3 classes/types, 1 functions
- [`MainWindow/Conversations/ConversationRepository.swift`](api/app-swift/MainWindow_Conversations_ConversationRepository_swift.md) — 11 classes/types, 0 functions
- [`MainWindow/Conversations/ConversationSummaryTaskPromoter.swift`](api/app-swift/MainWindow_Conversations_ConversationSummaryTaskPromoter_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Conversations/FailedConversationsActivitySection.swift`](api/app-swift/MainWindow_Conversations_FailedConversationsActivitySection_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Conversations/HomeFailurePlacement.swift`](api/app-swift/MainWindow_Conversations_HomeFailurePlacement_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Conversations/MeetingFollowUpDraftSheet.swift`](api/app-swift/MainWindow_Conversations_MeetingFollowUpDraftSheet_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Conversations/MeetingMemoryBriefCard.swift`](api/app-swift/MainWindow_Conversations_MeetingMemoryBriefCard_swift.md) — 1 classes/types, 0 functions

### `MainWindow/Dashboard/`

- [`MainWindow/Dashboard/AnalyticsManager+DailySummary.swift`](api/app-swift/MainWindow_Dashboard_AnalyticsManager+DailySummary_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Dashboard/ChatDailyRecapRow.swift`](api/app-swift/MainWindow_Dashboard_ChatDailyRecapRow_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Dashboard/ChatDailySummaryCoordinator.swift`](api/app-swift/MainWindow_Dashboard_ChatDailySummaryCoordinator_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Dashboard/ChatDailySummaryPresentation.swift`](api/app-swift/MainWindow_Dashboard_ChatDailySummaryPresentation_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Dashboard/DailyRecapPage.swift`](api/app-swift/MainWindow_Dashboard_DailyRecapPage_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Dashboard/DashboardViewModel.swift`](api/app-swift/MainWindow_Dashboard_DashboardViewModel_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Dashboard/DayZeroChips.swift`](api/app-swift/MainWindow_Dashboard_DayZeroChips_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Dashboard/HomeDailySummaryStatsRow.swift`](api/app-swift/MainWindow_Dashboard_HomeDailySummaryStatsRow_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Dashboard/HomeDailySummaryStore.swift`](api/app-swift/MainWindow_Dashboard_HomeDailySummaryStore_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Dashboard/HomeSuggestionsStore.swift`](api/app-swift/MainWindow_Dashboard_HomeSuggestionsStore_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/Dashboard/MemoryReviewCard.swift`](api/app-swift/MainWindow_Dashboard_MemoryReviewCard_swift.md) — 14 classes/types, 0 functions
- [`MainWindow/Dashboard/MemoryReviewRowView.swift`](api/app-swift/MainWindow_Dashboard_MemoryReviewRowView_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Dashboard/TaskNavigationRequestStore.swift`](api/app-swift/MainWindow_Dashboard_TaskNavigationRequestStore_swift.md) — 2 classes/types, 0 functions

### `MainWindow/ItemLinks/`

- [`MainWindow/ItemLinks/ItemLinkListSheet.swift`](api/app-swift/MainWindow_ItemLinks_ItemLinkListSheet_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/ItemLinks/ItemLinkPresenter.swift`](api/app-swift/MainWindow_ItemLinks_ItemLinkPresenter_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/ItemLinks/ItemLinkRoute.swift`](api/app-swift/MainWindow_ItemLinks_ItemLinkRoute_swift.md) — 4 classes/types, 0 functions

### `MainWindow/Pages/`

- [`MainWindow/Pages/APIClient+XConnector.swift`](api/app-swift/MainWindow_Pages_APIClient+XConnector_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/Pages/AgentConnectPickerSheet.swift`](api/app-swift/MainWindow_Pages_AgentConnectPickerSheet_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/AgentExtensionsSections.swift`](api/app-swift/MainWindow_Pages_AgentExtensionsSections_swift.md) — 10 classes/types, 0 functions
- [`MainWindow/Pages/AnimatedGIFView.swift`](api/app-swift/MainWindow_Pages_AnimatedGIFView_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/AppsCatalogKind.swift`](api/app-swift/MainWindow_Pages_AppsCatalogKind_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/AppsPage.swift`](api/app-swift/MainWindow_Pages_AppsPage_swift.md) — 34 classes/types, 0 functions
- [`MainWindow/Pages/AppsPageHeaderControls.swift`](api/app-swift/MainWindow_Pages_AppsPageHeaderControls_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/Pages/AppsSectionNavigation.swift`](api/app-swift/MainWindow_Pages_AppsSectionNavigation_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/ChatErrorCard.swift`](api/app-swift/MainWindow_Pages_ChatErrorCard_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/ChatLabView.swift`](api/app-swift/MainWindow_Pages_ChatLabView_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/Pages/ConnectorImportOperations.swift`](api/app-swift/MainWindow_Pages_ConnectorImportOperations_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/ConnectorImportRunner.swift`](api/app-swift/MainWindow_Pages_ConnectorImportRunner_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/Pages/ConversationAppSelectorSheet.swift`](api/app-swift/MainWindow_Pages_ConversationAppSelectorSheet_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/ConversationDetailHeader.swift`](api/app-swift/MainWindow_Pages_ConversationDetailHeader_swift.md) — 6 classes/types, 1 functions
- [`MainWindow/Pages/ConversationDetailRequestIdentity.swift`](api/app-swift/MainWindow_Pages_ConversationDetailRequestIdentity_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/ConversationDetailSections.swift`](api/app-swift/MainWindow_Pages_ConversationDetailSections_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/Pages/ConversationDetailView.swift`](api/app-swift/MainWindow_Pages_ConversationDetailView_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/Pages/ConversationSummaryAppPicker.swift`](api/app-swift/MainWindow_Pages_ConversationSummaryAppPicker_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/ConversationSummaryProvenanceState.swift`](api/app-swift/MainWindow_Pages_ConversationSummaryProvenanceState_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/ConversationSummarySelection.swift`](api/app-swift/MainWindow_Pages_ConversationSummarySelection_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/Pages/ConversationsPage.swift`](api/app-swift/MainWindow_Pages_ConversationsPage_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/DismissableSheet.swift`](api/app-swift/MainWindow_Pages_DismissableSheet_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/Extensions/ExtensionDetailSheet.swift`](api/app-swift/MainWindow_Pages_Extensions_ExtensionDetailSheet_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Extensions/MarketplaceSetupQAHooks.swift`](api/app-swift/MainWindow_Pages_Extensions_MarketplaceSetupQAHooks_swift.md) — 2 classes/types, 1 functions
- [`MainWindow/Pages/GoogleCalendarSelectionEditor.swift`](api/app-swift/MainWindow_Pages_GoogleCalendarSelectionEditor_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/HomeAskBarControls.swift`](api/app-swift/MainWindow_Pages_HomeAskBarControls_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/Pages/HomePresentationTokens.swift`](api/app-swift/MainWindow_Pages_HomePresentationTokens_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/HomeStagePresentation.swift`](api/app-swift/MainWindow_Pages_HomeStagePresentation_swift.md) — 3 classes/types, 1 functions
- [`MainWindow/Pages/HomeStatusStore.swift`](api/app-swift/MainWindow_Pages_HomeStatusStore_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/Pages/ManualInstallationDisclosure.swift`](api/app-swift/MainWindow_Pages_ManualInstallationDisclosure_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/MemoriesPage.swift`](api/app-swift/MainWindow_Pages_MemoriesPage_swift.md) — 8 classes/types, 0 functions
- [`MainWindow/Pages/MemoriesViewModel+CacheMaintenance.swift`](api/app-swift/MainWindow_Pages_MemoriesViewModel+CacheMaintenance_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/MemoriesViewModel+DeleteRecovery.swift`](api/app-swift/MainWindow_Pages_MemoriesViewModel+DeleteRecovery_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/MemoriesViewModel+ReconcileRetry.swift`](api/app-swift/MainWindow_Pages_MemoriesViewModel+ReconcileRetry_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/Pages/MemoriesViewModel+SearchAnalytics.swift`](api/app-swift/MainWindow_Pages_MemoriesViewModel+SearchAnalytics_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/MemoryEditorSheets.swift`](api/app-swift/MainWindow_Pages_MemoryEditorSheets_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/MemoryExport/MemoryExportDestination.swift`](api/app-swift/MainWindow_Pages_MemoryExport_MemoryExportDestination_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/MemoryExport/MemoryExportModels.swift`](api/app-swift/MainWindow_Pages_MemoryExport_MemoryExportModels_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/Pages/MemoryExportDestinationSheet.swift`](api/app-swift/MainWindow_Pages_MemoryExportDestinationSheet_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/CanonicalMemoryAtlasView.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_CanonicalMemoryAtlasView_swift.md) — 5 classes/types, 5 functions
- [`MainWindow/Pages/MemoryGraph/ForceDirectedSimulation.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_ForceDirectedSimulation_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasCatalogLayout.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasCatalogLayout_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasForceLayout.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasForceLayout_swift.md) — 4 classes/types, 1 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasGeometry.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasGeometry_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasInspector.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasInspector_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasIslands.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasIslands_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasLayoutEngine.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasLayoutEngine_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasModels.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasModels_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasOwnerIdentity.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasOwnerIdentity_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasPlayback.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasPlayback_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasPresentationPolicy.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasPresentationPolicy_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasRenderPlanCache.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasRenderPlanCache_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasRenderPlanner.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasRenderPlanner_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasSnapshotCache.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasSnapshotCache_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasSurfacePresentation.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasSurfacePresentation_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasTerritoryLabels.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasTerritoryLabels_swift.md) — 6 classes/types, 1 functions
- [`MainWindow/Pages/MemoryGraph/MemoryAtlasZoomPolicy.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryAtlasZoomPolicy_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/MemoryGraph/MemoryGraphPage.swift`](api/app-swift/MainWindow_Pages_MemoryGraph_MemoryGraphPage_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/Pages/MemoryProvenance.swift`](api/app-swift/MainWindow_Pages_MemoryProvenance_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/MemoryVisibilityGuardrails.swift`](api/app-swift/MainWindow_Pages_MemoryVisibilityGuardrails_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/NoteCitationContract.swift`](api/app-swift/MainWindow_Pages_NoteCitationContract_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/PermissionsPage.swift`](api/app-swift/MainWindow_Pages_PermissionsPage_swift.md) — 10 classes/types, 0 functions
- [`MainWindow/Pages/PermissionsPageChrome.swift`](api/app-swift/MainWindow_Pages_PermissionsPageChrome_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/PersonaPage.swift`](api/app-swift/MainWindow_Pages_PersonaPage_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Components/AppRuleEditorView.swift`](api/app-swift/MainWindow_Pages_Settings_Components_AppRuleEditorView_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Components/AssistantVoicePicker.swift`](api/app-swift/MainWindow_Pages_Settings_Components_AssistantVoicePicker_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Components/BillingWebFlow.swift`](api/app-swift/MainWindow_Pages_Settings_Components_BillingWebFlow_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Components/SearchableDropdown.swift`](api/app-swift/MainWindow_Pages_Settings_Components_SearchableDropdown_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Components/SettingsContentView+BillingHelpers.swift`](api/app-swift/MainWindow_Pages_Settings_Components_SettingsContentView+BillingHelpers_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Components/SettingsContentView+Controls.swift`](api/app-swift/MainWindow_Pages_Settings_Components_SettingsContentView+Controls_swift.md) — 4 classes/types, 1 functions
- [`MainWindow/Pages/Settings/Components/SettingsContentView+SettingsUpdates.swift`](api/app-swift/MainWindow_Pages_Settings_Components_SettingsContentView+SettingsUpdates_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Components/SettingsGlassKit.swift`](api/app-swift/MainWindow_Pages_Settings_Components_SettingsGlassKit_swift.md) — 11 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Components/SettingsSelection.swift`](api/app-swift/MainWindow_Pages_Settings_Components_SettingsSelection_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/DataExport/AccountDataExportModel.swift`](api/app-swift/MainWindow_Pages_Settings_DataExport_AccountDataExportModel_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/DataExport/AccountDataExportView.swift`](api/app-swift/MainWindow_Pages_Settings_DataExport_AccountDataExportView_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/HiddenSettingsSurfacesPolicy.swift`](api/app-swift/MainWindow_Pages_Settings_HiddenSettingsSurfacesPolicy_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/MicrophonePickerCard.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_MicrophonePickerCard_swift.md) — 1 classes/types, 2 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+AccountBilling.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+AccountBilling_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+Advanced.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+Advanced_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+Assistants.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+Assistants_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+DeveloperKeys.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+DeveloperKeys_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+FloatingBarAndChat.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+FloatingBarAndChat_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+General.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+General_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+Integrations.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+Integrations_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+NotificationsPrivacy.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+NotificationsPrivacy_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+Rewind.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+Rewind_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+Storefront.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+Storefront_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Sections/SettingsContentView+Transcription.swift`](api/app-swift/MainWindow_Pages_Settings_Sections_SettingsContentView+Transcription_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/Pages/Settings/SettingsViewModel.swift`](api/app-swift/MainWindow_Pages_Settings_SettingsViewModel_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Storefront/PlanStorefront.swift`](api/app-swift/MainWindow_Pages_Settings_Storefront_PlanStorefront_swift.md) — 13 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Storefront/StorefrontPlansSection.swift`](api/app-swift/MainWindow_Pages_Settings_Storefront_StorefrontPlansSection_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/Settings/Storefront/StorefrontPlansView.swift`](api/app-swift/MainWindow_Pages_Settings_Storefront_StorefrontPlansView_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Pages/SettingsPage.swift`](api/app-swift/MainWindow_Pages_SettingsPage_swift.md) — 5 classes/types, 0 functions
- [`MainWindow/Pages/ShortcutsSettingsSection.swift`](api/app-swift/MainWindow_Pages_ShortcutsSettingsSection_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Pages/TasksPage.swift`](api/app-swift/MainWindow_Pages_TasksPage_swift.md) — 25 classes/types, 0 functions
- [`MainWindow/Pages/TasksViewModel+SearchAnalytics.swift`](api/app-swift/MainWindow_Pages_TasksViewModel+SearchAnalytics_swift.md) — 1 classes/types, 0 functions

### `MainWindow/QueryShell/`

- [`MainWindow/QueryShell/ActivityDestinationChip.swift`](api/app-swift/MainWindow_QueryShell_ActivityDestinationChip_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/QueryShell/ActivityHubTab.swift`](api/app-swift/MainWindow_QueryShell_ActivityHubTab_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/QueryShell/OmiQueryDotMark.swift`](api/app-swift/MainWindow_QueryShell_OmiQueryDotMark_swift.md) — 2 classes/types, 1 functions
- [`MainWindow/QueryShell/QueryAnswerThread.swift`](api/app-swift/MainWindow_QueryShell_QueryAnswerThread_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/QueryShell/QueryChatCapability.swift`](api/app-swift/MainWindow_QueryShell_QueryChatCapability_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/QueryShell/QueryHeroBar.swift`](api/app-swift/MainWindow_QueryShell_QueryHeroBar_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/QueryShell/QueryResultsPanel.swift`](api/app-swift/MainWindow_QueryShell_QueryResultsPanel_swift.md) — 6 classes/types, 0 functions
- [`MainWindow/QueryShell/QuerySearchBar.swift`](api/app-swift/MainWindow_QueryShell_QuerySearchBar_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/QueryShell/QueryShellHome.swift`](api/app-swift/MainWindow_QueryShell_QueryShellHome_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/QueryShell/QueryShellModel.swift`](api/app-swift/MainWindow_QueryShell_QueryShellModel_swift.md) — 18 classes/types, 0 functions
- [`MainWindow/QueryShell/RecentScreensMenuContent.swift`](api/app-swift/MainWindow_QueryShell_RecentScreensMenuContent_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/QueryShell/ShellListeningModeMenu.swift`](api/app-swift/MainWindow_QueryShell_ShellListeningModeMenu_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/QueryShell/ShellStatusIcons.swift`](api/app-swift/MainWindow_QueryShell_ShellStatusIcons_swift.md) — 6 classes/types, 0 functions

### `MainWindow/Referrals/`

- [`MainWindow/Referrals/ReferralProgramView.swift`](api/app-swift/MainWindow_Referrals_ReferralProgramView_swift.md) — 6 classes/types, 0 functions

### `MainWindow/SecondBrain/`

- [`MainWindow/SecondBrain/SBComponents.swift`](api/app-swift/MainWindow_SecondBrain_SBComponents_swift.md) — 10 classes/types, 1 functions

### `MainWindow/Spine/`

- [`MainWindow/Spine/SpineDayRecapRow.swift`](api/app-swift/MainWindow_Spine_SpineDayRecapRow_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Spine/SpineHourRail.swift`](api/app-swift/MainWindow_Spine_SpineHourRail_swift.md) — 2 classes/types, 0 functions
- [`MainWindow/Spine/SpineHydration.swift`](api/app-swift/MainWindow_Spine_SpineHydration_swift.md) — 4 classes/types, 0 functions
- [`MainWindow/Spine/SpineModel.swift`](api/app-swift/MainWindow_Spine_SpineModel_swift.md) — 15 classes/types, 0 functions
- [`MainWindow/Spine/SpineRowViews.swift`](api/app-swift/MainWindow_Spine_SpineRowViews_swift.md) — 11 classes/types, 0 functions
- [`MainWindow/Spine/SpineScreenIndex.swift`](api/app-swift/MainWindow_Spine_SpineScreenIndex_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Spine/SpineStore.swift`](api/app-swift/MainWindow_Spine_SpineStore_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Spine/SpineStream.swift`](api/app-swift/MainWindow_Spine_SpineStream_swift.md) — 7 classes/types, 0 functions

### `MainWindow/Tasks/`

- [`MainWindow/Tasks/RewindEvidenceCard.swift`](api/app-swift/MainWindow_Tasks_RewindEvidenceCard_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/Tasks/SuggestedTasksSection.swift`](api/app-swift/MainWindow_Tasks_SuggestedTasksSection_swift.md) — 8 classes/types, 3 functions
- [`MainWindow/Tasks/SuggestedTasksStore.swift`](api/app-swift/MainWindow_Tasks_SuggestedTasksStore_swift.md) — 16 classes/types, 0 functions
- [`MainWindow/Tasks/TaskBulkOperationCoordinator.swift`](api/app-swift/MainWindow_Tasks_TaskBulkOperationCoordinator_swift.md) — 7 classes/types, 0 functions
- [`MainWindow/Tasks/TaskDetailPanel.swift`](api/app-swift/MainWindow_Tasks_TaskDetailPanel_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Tasks/TaskDetailPanelPolicy.swift`](api/app-swift/MainWindow_Tasks_TaskDetailPanelPolicy_swift.md) — 9 classes/types, 0 functions
- [`MainWindow/Tasks/TaskDetailSourceNavigator.swift`](api/app-swift/MainWindow_Tasks_TaskDetailSourceNavigator_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Tasks/TaskMultiSelection.swift`](api/app-swift/MainWindow_Tasks_TaskMultiSelection_swift.md) — 3 classes/types, 0 functions
- [`MainWindow/Tasks/TasksEscapeHandling.swift`](api/app-swift/MainWindow_Tasks_TasksEscapeHandling_swift.md) — 1 classes/types, 0 functions
- [`MainWindow/Tasks/TasksViewModel+MultiSelection.swift`](api/app-swift/MainWindow_Tasks_TasksViewModel+MultiSelection_swift.md) — 1 classes/types, 0 functions

### `MeetingDetector.swift/`

- [`MeetingDetector.swift`](api/app-swift/MeetingDetector_swift.md) — 2 classes/types, 0 functions

### `MeetingScreenshots/`

- [`MeetingScreenshots/MeetingBannerPalette.swift`](api/app-swift/MeetingScreenshots_MeetingBannerPalette_swift.md) — 3 classes/types, 0 functions
- [`MeetingScreenshots/MeetingEvidenceAuthorization.swift`](api/app-swift/MeetingScreenshots_MeetingEvidenceAuthorization_swift.md) — 2 classes/types, 0 functions
- [`MeetingScreenshots/MeetingFrameJudge.swift`](api/app-swift/MeetingScreenshots_MeetingFrameJudge_swift.md) — 2 classes/types, 0 functions
- [`MeetingScreenshots/MeetingFrameSelector.swift`](api/app-swift/MeetingScreenshots_MeetingFrameSelector_swift.md) — 5 classes/types, 0 functions
- [`MeetingScreenshots/MeetingFrameSimilarity.swift`](api/app-swift/MeetingScreenshots_MeetingFrameSimilarity_swift.md) — 1 classes/types, 0 functions
- [`MeetingScreenshots/MeetingNoteScreenshotViews.swift`](api/app-swift/MeetingScreenshots_MeetingNoteScreenshotViews_swift.md) — 7 classes/types, 0 functions
- [`MeetingScreenshots/MeetingScreenEvidencePass.swift`](api/app-swift/MeetingScreenshots_MeetingScreenEvidencePass_swift.md) — 3 classes/types, 1 functions
- [`MeetingScreenshots/MeetingScreenshotsStore.swift`](api/app-swift/MeetingScreenshots_MeetingScreenshotsStore_swift.md) — 3 classes/types, 0 functions
- [`MeetingScreenshots/ScreenFrameEgressWireTypes.swift`](api/app-swift/MeetingScreenshots_ScreenFrameEgressWireTypes_swift.md) — 16 classes/types, 0 functions

### `MemoryBankConnector.swift/`

- [`MemoryBankConnector.swift`](api/app-swift/MemoryBankConnector_swift.md) — 3 classes/types, 0 functions

### `MemoryExportConnectionDetector.swift/`

- [`MemoryExportConnectionDetector.swift`](api/app-swift/MemoryExportConnectionDetector_swift.md) — 2 classes/types, 0 functions

### `MemoryExportExecutor.swift/`

- [`MemoryExportExecutor.swift`](api/app-swift/MemoryExportExecutor_swift.md) — 5 classes/types, 0 functions

### `MemoryExportService.swift/`

- [`MemoryExportService.swift`](api/app-swift/MemoryExportService_swift.md) — 3 classes/types, 0 functions

### `ModelQoS.swift/`

- [`ModelQoS.swift`](api/app-swift/ModelQoS_swift.md) — 5 classes/types, 0 functions

### `NotificationRegistrationRepair.swift/`

- [`NotificationRegistrationRepair.swift`](api/app-swift/NotificationRegistrationRepair_swift.md) — 1 classes/types, 0 functions

### `NotionConnect/`

- [`NotionConnect/MemoryExportServiceNotion.swift`](api/app-swift/NotionConnect_MemoryExportServiceNotion_swift.md) — 1 classes/types, 0 functions
- [`NotionConnect/NotionMCPConnector.swift`](api/app-swift/NotionConnect_NotionMCPConnector_swift.md) — 4 classes/types, 2 functions

### `Observability/`

- [`Observability/AppStartupTiming.swift`](api/app-swift/Observability_AppStartupTiming_swift.md) — 1 classes/types, 0 functions
- [`Observability/DiagnosticLogRedactionPolicy.swift`](api/app-swift/Observability_DiagnosticLogRedactionPolicy_swift.md) — 1 classes/types, 0 functions

### `OmiApp.swift/`

- [`OmiApp.swift`](api/app-swift/OmiApp_swift.md) — 4 classes/types, 1 functions

### `OmiFlagStore.swift/`

- [`OmiFlagStore.swift`](api/app-swift/OmiFlagStore_swift.md) — 2 classes/types, 0 functions

### `OmiSupport/`

- [`OmiSupport/Dictionary+Deduplication.swift`](api/app-swift/OmiSupport_Dictionary+Deduplication_swift.md) — 1 classes/types, 0 functions

### `Onboarding/`

- [`Onboarding/FirstUseCase.swift`](api/app-swift/Onboarding_FirstUseCase_swift.md) — 2 classes/types, 0 functions
- [`Onboarding/FirstUseCasePreview.swift`](api/app-swift/Onboarding_FirstUseCasePreview_swift.md) — 1 classes/types, 0 functions
- [`Onboarding/OnboardingAnswerWriteGate.swift`](api/app-swift/Onboarding_OnboardingAnswerWriteGate_swift.md) — 2 classes/types, 0 functions
- [`Onboarding/OnboardingChatPersistence.swift`](api/app-swift/Onboarding_OnboardingChatPersistence_swift.md) — 1 classes/types, 0 functions
- [`Onboarding/OnboardingFlow.swift`](api/app-swift/Onboarding_OnboardingFlow_swift.md) — 5 classes/types, 0 functions
- [`Onboarding/OnboardingGlassChrome.swift`](api/app-swift/Onboarding_OnboardingGlassChrome_swift.md) — 4 classes/types, 0 functions
- [`Onboarding/OnboardingImportEvidenceService.swift`](api/app-swift/Onboarding_OnboardingImportEvidenceService_swift.md) — 9 classes/types, 0 functions
- [`Onboarding/OnboardingMemoryLogImportService.swift`](api/app-swift/Onboarding_OnboardingMemoryLogImportService_swift.md) — 5 classes/types, 0 functions
- [`Onboarding/OnboardingPagedIntroCoordinator.swift`](api/app-swift/Onboarding_OnboardingPagedIntroCoordinator_swift.md) — 4 classes/types, 0 functions
- [`Onboarding/OnboardingPromptSuggestions.swift`](api/app-swift/Onboarding_OnboardingPromptSuggestions_swift.md) — 2 classes/types, 0 functions
- [`Onboarding/OnboardingWebResearchService.swift`](api/app-swift/Onboarding_OnboardingWebResearchService_swift.md) — 2 classes/types, 0 functions
- [`Onboarding/PermissionDragGuidance.swift`](api/app-swift/Onboarding_PermissionDragGuidance_swift.md) — 2 classes/types, 0 functions

### `Onboarding/Cinematic/`

- [`Onboarding/Cinematic/OmiCinematicDirector.swift`](api/app-swift/Onboarding_Cinematic_OmiCinematicDirector_swift.md) — 5 classes/types, 0 functions
- [`Onboarding/Cinematic/OmiCinematicMark.swift`](api/app-swift/Onboarding_Cinematic_OmiCinematicMark_swift.md) — 6 classes/types, 0 functions
- [`Onboarding/Cinematic/OmiCinematicSequence.swift`](api/app-swift/Onboarding_Cinematic_OmiCinematicSequence_swift.md) — 8 classes/types, 0 functions
- [`Onboarding/Cinematic/OmiCinematicWindowArt.swift`](api/app-swift/Onboarding_Cinematic_OmiCinematicWindowArt_swift.md) — 10 classes/types, 0 functions
- [`Onboarding/Cinematic/OmiCinematicWindows.swift`](api/app-swift/Onboarding_Cinematic_OmiCinematicWindows_swift.md) — 3 classes/types, 0 functions
- [`Onboarding/Cinematic/OmiOnboardingCinematic.swift`](api/app-swift/Onboarding_Cinematic_OmiOnboardingCinematic_swift.md) — 1 classes/types, 0 functions
- [`Onboarding/Cinematic/OmiOnboardingSound.swift`](api/app-swift/Onboarding_Cinematic_OmiOnboardingSound_swift.md) — 11 classes/types, 1 functions

### `Onboarding/SecondBrain/`

- [`Onboarding/SecondBrain/AnalyticsManager+OnboardingSteps.swift`](api/app-swift/Onboarding_SecondBrain_AnalyticsManager+OnboardingSteps_swift.md) — 5 classes/types, 0 functions
- [`Onboarding/SecondBrain/OnboardingOpenerComposer.swift`](api/app-swift/Onboarding_SecondBrain_OnboardingOpenerComposer_swift.md) — 4 classes/types, 0 functions
- [`Onboarding/SecondBrain/SBOnboardingIntroGate.swift`](api/app-swift/Onboarding_SecondBrain_SBOnboardingIntroGate_swift.md) — 1 classes/types, 0 functions
- [`Onboarding/SecondBrain/SBOnboardingModel+History.swift`](api/app-swift/Onboarding_SecondBrain_SBOnboardingModel+History_swift.md) — 2 classes/types, 0 functions
- [`Onboarding/SecondBrain/SBOnboardingModel+Steps.swift`](api/app-swift/Onboarding_SecondBrain_SBOnboardingModel+Steps_swift.md) — 8 classes/types, 0 functions
- [`Onboarding/SecondBrain/SBOnboardingModel.swift`](api/app-swift/Onboarding_SecondBrain_SBOnboardingModel_swift.md) — 8 classes/types, 0 functions
- [`Onboarding/SecondBrain/SBOnboardingPermissionIntentPolicy.swift`](api/app-swift/Onboarding_SecondBrain_SBOnboardingPermissionIntentPolicy_swift.md) — 1 classes/types, 0 functions
- [`Onboarding/SecondBrain/SBOnboardingPermissionRuntime.swift`](api/app-swift/Onboarding_SecondBrain_SBOnboardingPermissionRuntime_swift.md) — 5 classes/types, 0 functions
- [`Onboarding/SecondBrain/SBOnboardingScreenDemoFooter.swift`](api/app-swift/Onboarding_SecondBrain_SBOnboardingScreenDemoFooter_swift.md) — 2 classes/types, 0 functions
- [`Onboarding/SecondBrain/SBOnboardingView.swift`](api/app-swift/Onboarding_SecondBrain_SBOnboardingView_swift.md) — 3 classes/types, 2 functions
- [`Onboarding/SecondBrain/SBPostOnboardingGuidance.swift`](api/app-swift/Onboarding_SecondBrain_SBPostOnboardingGuidance_swift.md) — 6 classes/types, 0 functions
- [`Onboarding/SecondBrain/ThreeDoorsDemoPage.swift`](api/app-swift/Onboarding_SecondBrain_ThreeDoorsDemoPage_swift.md) — 1 classes/types, 0 functions

### `PipeProcessRunner.swift/`

- [`PipeProcessRunner.swift`](api/app-swift/PipeProcessRunner_swift.md) — 3 classes/types, 2 functions

### `PollingConfig.swift/`

- [`PollingConfig.swift`](api/app-swift/PollingConfig_swift.md) — 1 classes/types, 0 functions

### `PostHogManager.swift/`

- [`PostHogManager.swift`](api/app-swift/PostHogManager_swift.md) — 2 classes/types, 0 functions

### `PostOnboardingPromptViews.swift/`

- [`PostOnboardingPromptViews.swift`](api/app-swift/PostOnboardingPromptViews_swift.md) — 2 classes/types, 0 functions

### `Preferences/`

- [`Preferences/LaunchAtLoginPreference.swift`](api/app-swift/Preferences_LaunchAtLoginPreference_swift.md) — 2 classes/types, 0 functions

### `ProactiveAssistants/`

- [`ProactiveAssistants/MonitoringSessionStore.swift`](api/app-swift/ProactiveAssistants_MonitoringSessionStore_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/MonitoringSessionTracker.swift`](api/app-swift/ProactiveAssistants_MonitoringSessionTracker_swift.md) — 8 classes/types, 0 functions
- [`ProactiveAssistants/MonitoringTelemetry.swift`](api/app-swift/ProactiveAssistants_MonitoringTelemetry_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/ProactiveAssistantsPlugin+CaptureStatus.swift`](api/app-swift/ProactiveAssistants_ProactiveAssistantsPlugin+CaptureStatus_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/ProactiveAssistantsPlugin+NotificationSettings.swift`](api/app-swift/ProactiveAssistants_ProactiveAssistantsPlugin+NotificationSettings_swift.md) — 8 classes/types, 0 functions
- [`ProactiveAssistants/ProactiveAssistantsPlugin+RewindCapture.swift`](api/app-swift/ProactiveAssistants_ProactiveAssistantsPlugin+RewindCapture_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/ProactiveAssistantsPlugin+ScreenCaptureHealth.swift`](api/app-swift/ProactiveAssistants_ProactiveAssistantsPlugin+ScreenCaptureHealth_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/ProactiveAssistantsPlugin+SuggestionProbe.swift`](api/app-swift/ProactiveAssistants_ProactiveAssistantsPlugin+SuggestionProbe_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/ProactiveAssistantsPlugin.swift`](api/app-swift/ProactiveAssistants_ProactiveAssistantsPlugin_swift.md) — 4 classes/types, 0 functions
- [`ProactiveAssistants/ProactiveCaptureStatusSnapshot.swift`](api/app-swift/ProactiveAssistants_ProactiveCaptureStatusSnapshot_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/ProactiveCaptureStatusSnapshotRegistration.swift`](api/app-swift/ProactiveAssistants_ProactiveCaptureStatusSnapshotRegistration_swift.md) — 2 classes/types, 0 functions

### `ProactiveAssistants/Assistants/`

- [`ProactiveAssistants/Assistants/Goals/GoalGenerationService.swift`](api/app-swift/ProactiveAssistants_Assistants_Goals_GoalGenerationService_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/Goals/GoalModels.swift`](api/app-swift/ProactiveAssistants_Assistants_Goals_GoalModels_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/Goals/GoalPrompts.swift`](api/app-swift/ProactiveAssistants_Assistants_Goals_GoalPrompts_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/Goals/GoalsAIService.swift`](api/app-swift/ProactiveAssistants_Assistants_Goals_GoalsAIService_swift.md) — 5 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/MemoryExtraction/MemoryAdmissionGate.swift`](api/app-swift/ProactiveAssistants_Assistants_MemoryExtraction_MemoryAdmissionGate_swift.md) — 4 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/MemoryExtraction/MemoryAssistant.swift`](api/app-swift/ProactiveAssistants_Assistants_MemoryExtraction_MemoryAssistant_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/MemoryExtraction/MemoryAssistantSettings.swift`](api/app-swift/ProactiveAssistants_Assistants_MemoryExtraction_MemoryAssistantSettings_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/MemoryExtraction/MemoryAssistantTelemetry.swift`](api/app-swift/ProactiveAssistants_Assistants_MemoryExtraction_MemoryAssistantTelemetry_swift.md) — 12 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/MemoryExtraction/MemoryExtractionModels.swift`](api/app-swift/ProactiveAssistants_Assistants_MemoryExtraction_MemoryExtractionModels_swift.md) — 7 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/Suggestions/SuggestionAssistant.swift`](api/app-swift/ProactiveAssistants_Assistants_Suggestions_SuggestionAssistant_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/Suggestions/SuggestionAssistantSettings.swift`](api/app-swift/ProactiveAssistants_Assistants_Suggestions_SuggestionAssistantSettings_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/Suggestions/SuggestionAssistantTelemetry.swift`](api/app-swift/ProactiveAssistants_Assistants_Suggestions_SuggestionAssistantTelemetry_swift.md) — 12 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/Suggestions/SuggestionModels.swift`](api/app-swift/ProactiveAssistants_Assistants_Suggestions_SuggestionModels_swift.md) — 18 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/Suggestions/SuggestionTaskNudgeLedger.swift`](api/app-swift/ProactiveAssistants_Assistants_Suggestions_SuggestionTaskNudgeLedger_swift.md) — 7 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskAgent/TaskAgentSettings.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskAgent_TaskAgentSettings_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskAgent/TaskAgentStatusRegistry.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskAgent_TaskAgentStatusRegistry_swift.md) — 4 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskAgent/TaskChatCoordinator.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskAgent_TaskChatCoordinator_swift.md) — 5 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskAgent/TaskChatRuntime.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskAgent_TaskChatRuntime_swift.md) — 5 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskAgent/TaskChatState.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskAgent_TaskChatState_swift.md) — 5 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskAgent/TaskThreadProjection.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskAgent_TaskThreadProjection_swift.md) — 12 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskAgent/TaskWorkstreamContinuity.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskAgent_TaskWorkstreamContinuity_swift.md) — 15 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenCandidateAdapter.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenCandidateAdapter_swift.md) — 15 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskAuthority.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskAuthority_swift.md) — 7 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskDelivery.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskDelivery_swift.md) — 7 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskErrors.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskErrors_swift.md) — 4 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskFrameMailbox.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskFrameMailbox_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskPipeline.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskPipeline_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskPolicy.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskPolicy_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskPrompt.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskPrompt_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskResponse.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskResponse_swift.md) — 8 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskTelemetry.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskTelemetry_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskTransport.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_ScreenTaskTransport_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/TaskAssistant+Delivery.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_TaskAssistant+Delivery_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/TaskAssistant+ScreenTask.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_TaskAssistant+ScreenTask_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/TaskAssistant.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_TaskAssistant_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/TaskAssistantSettings.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_TaskAssistantSettings_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/TaskDeduplicationService.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_TaskDeduplicationService_swift.md) — 4 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/TaskModels.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_TaskModels_swift.md) — 19 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/TaskPrioritizationService.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_TaskPrioritizationService_swift.md) — 6 classes/types, 0 functions
- [`ProactiveAssistants/Assistants/TaskExtraction/TaskPromotionService.swift`](api/app-swift/ProactiveAssistants_Assistants_TaskExtraction_TaskPromotionService_swift.md) — 2 classes/types, 0 functions

### `ProactiveAssistants/ContextReminders/`

- [`ProactiveAssistants/ContextReminders/ContextReminderCard.swift`](api/app-swift/ProactiveAssistants_ContextReminders_ContextReminderCard_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/ContextReminders/ContextReminderCoordinator.swift`](api/app-swift/ProactiveAssistants_ContextReminders_ContextReminderCoordinator_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/ContextReminders/ContextReminderStore.swift`](api/app-swift/ProactiveAssistants_ContextReminders_ContextReminderStore_swift.md) — 4 classes/types, 0 functions

### `ProactiveAssistants/Core/`

- [`ProactiveAssistants/Core/AssistantCoordinator.swift`](api/app-swift/ProactiveAssistants_Core_AssistantCoordinator_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/AssistantProtocol.swift`](api/app-swift/ProactiveAssistants_Core_AssistantProtocol_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/Core/AsyncFirstResolved.swift`](api/app-swift/ProactiveAssistants_Core_AsyncFirstResolved_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/BetaDogfoodRollout.swift`](api/app-swift/ProactiveAssistants_Core_BetaDogfoodRollout_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/CapturedFrame.swift`](api/app-swift/ProactiveAssistants_Core_CapturedFrame_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/ContextDetection.swift`](api/app-swift/ProactiveAssistants_Core_ContextDetection_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/ContextSubjectBindingService.swift`](api/app-swift/ProactiveAssistants_Core_ContextSubjectBindingService_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/Core/ContextTitleNormalizer.swift`](api/app-swift/ProactiveAssistants_Core_ContextTitleNormalizer_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/EnvironmentalSpeakerContext.swift`](api/app-swift/ProactiveAssistants_Core_EnvironmentalSpeakerContext_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/Core/GeminiClient.swift`](api/app-swift/ProactiveAssistants_Core_GeminiClient_swift.md) — 64 classes/types, 0 functions
- [`ProactiveAssistants/Core/GeminiLane.swift`](api/app-swift/ProactiveAssistants_Core_GeminiLane_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/Core/GeminiProxyRequestHeaders.swift`](api/app-swift/ProactiveAssistants_Core_GeminiProxyRequestHeaders_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/MediaPlaybackIdleExemption.swift`](api/app-swift/ProactiveAssistants_Core_MediaPlaybackIdleExemption_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/Core/ProactiveAssistantOrchestrationPolicy.swift`](api/app-swift/ProactiveAssistants_Core_ProactiveAssistantOrchestrationPolicy_swift.md) — 13 classes/types, 0 functions
- [`ProactiveAssistants/Core/ProactiveCaptureSystemProbe.swift`](api/app-swift/ProactiveAssistants_Core_ProactiveCaptureSystemProbe_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/Core/ProactiveExternalCaptureYield.swift`](api/app-swift/ProactiveAssistants_Core_ProactiveExternalCaptureYield_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/ScreenCaptureTargetPolicy.swift`](api/app-swift/ProactiveAssistants_Core_ScreenCaptureTargetPolicy_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/WindowMonitor.swift`](api/app-swift/ProactiveAssistants_Core_WindowMonitor_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Core/WorkHistoryHandle.swift`](api/app-swift/ProactiveAssistants_Core_WorkHistoryHandle_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/Core/WorkHistoryHandleExtractor.swift`](api/app-swift/ProactiveAssistants_Core_WorkHistoryHandleExtractor_swift.md) — 1 classes/types, 0 functions

### `ProactiveAssistants/FirstRealApp/`

- [`ProactiveAssistants/FirstRealApp/AnalyticsManager+FirstRealAppCard.swift`](api/app-swift/ProactiveAssistants_FirstRealApp_AnalyticsManager+FirstRealAppCard_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/FirstRealApp/FirstRealAppCard.swift`](api/app-swift/ProactiveAssistants_FirstRealApp_FirstRealAppCard_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/FirstRealApp/FirstRealAppCardCoordinator.swift`](api/app-swift/ProactiveAssistants_FirstRealApp_FirstRealAppCardCoordinator_swift.md) — 5 classes/types, 0 functions
- [`ProactiveAssistants/FirstRealApp/FirstRealAppCardPolicy.swift`](api/app-swift/ProactiveAssistants_FirstRealApp_FirstRealAppCardPolicy_swift.md) — 6 classes/types, 0 functions

### `ProactiveAssistants/Services/`

- [`ProactiveAssistants/Services/AIUserProfileService.swift`](api/app-swift/ProactiveAssistants_Services_AIUserProfileService_swift.md) — 4 classes/types, 0 functions
- [`ProactiveAssistants/Services/AssistantSettings.swift`](api/app-swift/ProactiveAssistants_Services_AssistantSettings_swift.md) — 4 classes/types, 0 functions
- [`ProactiveAssistants/Services/DesktopUsageDailyReporter.swift`](api/app-swift/ProactiveAssistants_Services_DesktopUsageDailyReporter_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/Services/EmbeddingService.swift`](api/app-swift/ProactiveAssistants_Services_EmbeddingService_swift.md) — 4 classes/types, 0 functions
- [`ProactiveAssistants/Services/FloatingBarNotificationPreviewPolicy.swift`](api/app-swift/ProactiveAssistants_Services_FloatingBarNotificationPreviewPolicy_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Services/LocalProfileHistoryRetirement.swift`](api/app-swift/ProactiveAssistants_Services_LocalProfileHistoryRetirement_swift.md) — 9 classes/types, 0 functions
- [`ProactiveAssistants/Services/MeetingActionItemBannerService.swift`](api/app-swift/ProactiveAssistants_Services_MeetingActionItemBannerService_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/Services/MeetingNoteTakingNotice.swift`](api/app-swift/ProactiveAssistants_Services_MeetingNoteTakingNotice_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Services/NotificationDeliveryTelemetry.swift`](api/app-swift/ProactiveAssistants_Services_NotificationDeliveryTelemetry_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/Services/NotificationService.swift`](api/app-swift/ProactiveAssistants_Services_NotificationService_swift.md) — 7 classes/types, 0 functions
- [`ProactiveAssistants/Services/NotificationSettingsSyncCoordinator.swift`](api/app-swift/ProactiveAssistants_Services_NotificationSettingsSyncCoordinator_swift.md) — 5 classes/types, 0 functions
- [`ProactiveAssistants/Services/NotificationSpeech.swift`](api/app-swift/ProactiveAssistants_Services_NotificationSpeech_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/Services/OverlayService.swift`](api/app-swift/ProactiveAssistants_Services_OverlayService_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Services/SettingsSyncManager.swift`](api/app-swift/ProactiveAssistants_Services_SettingsSyncManager_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/Services/TaskContextualResurfacingService.swift`](api/app-swift/ProactiveAssistants_Services_TaskContextualResurfacingService_swift.md) — 30 classes/types, 0 functions

### `ProactiveAssistants/UI/`

- [`ProactiveAssistants/UI/AssistantPromptEditor.swift`](api/app-swift/ProactiveAssistants_UI_AssistantPromptEditor_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/UI/GlowBorderView.swift`](api/app-swift/ProactiveAssistants_UI_GlowBorderView_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/UI/GlowDemoWindow.swift`](api/app-swift/ProactiveAssistants_UI_GlowDemoWindow_swift.md) — 4 classes/types, 0 functions
- [`ProactiveAssistants/UI/GlowEdgeWindow.swift`](api/app-swift/ProactiveAssistants_UI_GlowEdgeWindow_swift.md) — 3 classes/types, 0 functions
- [`ProactiveAssistants/UI/GlowOverlayWindow.swift`](api/app-swift/ProactiveAssistants_UI_GlowOverlayWindow_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/UI/MemoryPromptEditorWindow.swift`](api/app-swift/ProactiveAssistants_UI_MemoryPromptEditorWindow_swift.md) — 1 classes/types, 0 functions
- [`ProactiveAssistants/UI/TaskPromptEditorWindow.swift`](api/app-swift/ProactiveAssistants_UI_TaskPromptEditorWindow_swift.md) — 2 classes/types, 0 functions
- [`ProactiveAssistants/UI/TaskTestRunnerWindow.swift`](api/app-swift/ProactiveAssistants_UI_TaskTestRunnerWindow_swift.md) — 4 classes/types, 0 functions

### `ProcessingConversationWatcher.swift/`

- [`ProcessingConversationWatcher.swift`](api/app-swift/ProcessingConversationWatcher_swift.md) — 1 classes/types, 0 functions

### `Providers/`

- [`Providers/AIProvider.swift`](api/app-swift/Providers_AIProvider_swift.md) — 1 classes/types, 0 functions
- [`Providers/AgentRuntimeRouting.swift`](api/app-swift/Providers_AgentRuntimeRouting_swift.md) — 7 classes/types, 0 functions
- [`Providers/AppProvider.swift`](api/app-swift/Providers_AppProvider_swift.md) — 2 classes/types, 0 functions
- [`Providers/ChatFirstBlockToolExecutor.swift`](api/app-swift/Providers_ChatFirstBlockToolExecutor_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatLocalHybridTool.swift`](api/app-swift/Providers_ChatLocalHybridTool_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider+AssistantTextNormalization.swift`](api/app-swift/Providers_ChatProvider+AssistantTextNormalization_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider+AuthSession.swift`](api/app-swift/Providers_ChatProvider+AuthSession_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider+AutomationSnapshot.swift`](api/app-swift/Providers_ChatProvider+AutomationSnapshot_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider+HarnessReset.swift`](api/app-swift/Providers_ChatProvider+HarnessReset_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider+JournalProjection.swift`](api/app-swift/Providers_ChatProvider+JournalProjection_swift.md) — 3 classes/types, 0 functions
- [`Providers/ChatProvider+MessageRating.swift`](api/app-swift/Providers_ChatProvider+MessageRating_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider+OnboardingJournal.swift`](api/app-swift/Providers_ChatProvider+OnboardingJournal_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider+OrphanRepair.swift`](api/app-swift/Providers_ChatProvider+OrphanRepair_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider+QuerySurface.swift`](api/app-swift/Providers_ChatProvider+QuerySurface_swift.md) — 2 classes/types, 0 functions
- [`Providers/ChatProvider+RecentFrameStaging.swift`](api/app-swift/Providers_ChatProvider+RecentFrameStaging_swift.md) — 3 classes/types, 0 functions
- [`Providers/ChatProvider+Skills.swift`](api/app-swift/Providers_ChatProvider+Skills_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider+VideoAttachments.swift`](api/app-swift/Providers_ChatProvider+VideoAttachments_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatProvider.swift`](api/app-swift/Providers_ChatProvider_swift.md) — 40 classes/types, 0 functions
- [`Providers/ChatSkillCatalog.swift`](api/app-swift/Providers_ChatSkillCatalog_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatToolExecutor+CanonicalGoals.swift`](api/app-swift/Providers_ChatToolExecutor+CanonicalGoals_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatToolExecutor+DeviceToolPermissions.swift`](api/app-swift/Providers_ChatToolExecutor+DeviceToolPermissions_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatToolExecutor+DeviceTools.swift`](api/app-swift/Providers_ChatToolExecutor+DeviceTools_swift.md) — 1 classes/types, 0 functions
- [`Providers/ChatToolExecutor+MemoryCreation.swift`](api/app-swift/Providers_ChatToolExecutor+MemoryCreation_swift.md) — 2 classes/types, 0 functions
- [`Providers/ChatToolExecutor+ScreenTextFallback.swift`](api/app-swift/Providers_ChatToolExecutor+ScreenTextFallback_swift.md) — 2 classes/types, 0 functions
- [`Providers/ChatToolExecutor.swift`](api/app-swift/Providers_ChatToolExecutor_swift.md) — 6 classes/types, 2 functions
- [`Providers/DeviceProvider.swift`](api/app-swift/Providers_DeviceProvider_swift.md) — 2 classes/types, 0 functions

### `RatingPrompt.swift/`

- [`RatingPrompt.swift`](api/app-swift/RatingPrompt_swift.md) — 5 classes/types, 0 functions

### `RealtimeOmni/`

- [`RealtimeOmni/AutoModelSelector.swift`](api/app-swift/RealtimeOmni_AutoModelSelector_swift.md) — 1 classes/types, 0 functions
- [`RealtimeOmni/RealtimeOmniService.swift`](api/app-swift/RealtimeOmni_RealtimeOmniService_swift.md) — 3 classes/types, 0 functions
- [`RealtimeOmni/RealtimeOmniSettings.swift`](api/app-swift/RealtimeOmni_RealtimeOmniSettings_swift.md) — 3 classes/types, 0 functions
- [`RealtimeOmni/RealtimeOmniTestHarness.swift`](api/app-swift/RealtimeOmni_RealtimeOmniTestHarness_swift.md) — 1 classes/types, 0 functions

### `RecordingTimer.swift/`

- [`RecordingTimer.swift`](api/app-swift/RecordingTimer_swift.md) — 1 classes/types, 0 functions

### `ReentrancyGate.swift/`

- [`ReentrancyGate.swift`](api/app-swift/ReentrancyGate_swift.md) — 1 classes/types, 0 functions

### `RemotePrompts.swift/`

- [`RemotePrompts.swift`](api/app-swift/RemotePrompts_swift.md) — 3 classes/types, 0 functions

### `ResourceMonitor.swift/`

- [`ResourceMonitor.swift`](api/app-swift/ResourceMonitor_swift.md) — 5 classes/types, 0 functions

### `Rewind/Core/`

- [`Rewind/Core/ActionItemModels.swift`](api/app-swift/Rewind_Core_ActionItemModels_swift.md) — 6 classes/types, 0 functions
- [`Rewind/Core/ActionItemStorage+BulkDelete.swift`](api/app-swift/Rewind_Core_ActionItemStorage+BulkDelete_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/ActionItemStorage.swift`](api/app-swift/Rewind_Core_ActionItemStorage_swift.md) — 2 classes/types, 0 functions
- [`Rewind/Core/ConversationDeletionIdentity.swift`](api/app-swift/Rewind_Core_ConversationDeletionIdentity_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/FinalizationRetryPolicy.swift`](api/app-swift/Rewind_Core_FinalizationRetryPolicy_swift.md) — 2 classes/types, 0 functions
- [`Rewind/Core/GoalRecord.swift`](api/app-swift/Rewind_Core_GoalRecord_swift.md) — 3 classes/types, 0 functions
- [`Rewind/Core/GoalStorage.swift`](api/app-swift/Rewind_Core_GoalStorage_swift.md) — 2 classes/types, 0 functions
- [`Rewind/Core/LegacyContextBucketMigrations.swift`](api/app-swift/Rewind_Core_LegacyContextBucketMigrations_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/LocalEmbeddingStore.swift`](api/app-swift/Rewind_Core_LocalEmbeddingStore_swift.md) — 6 classes/types, 0 functions
- [`Rewind/Core/MemoryLedgerMetadata.swift`](api/app-swift/Rewind_Core_MemoryLedgerMetadata_swift.md) — 2 classes/types, 0 functions
- [`Rewind/Core/MemoryModels.swift`](api/app-swift/Rewind_Core_MemoryModels_swift.md) — 5 classes/types, 0 functions
- [`Rewind/Core/MemoryStorage+StaleLocalOnlyPurge.swift`](api/app-swift/Rewind_Core_MemoryStorage+StaleLocalOnlyPurge_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/MemoryStorage.swift`](api/app-swift/Rewind_Core_MemoryStorage_swift.md) — 3 classes/types, 0 functions
- [`Rewind/Core/ObservationRecord.swift`](api/app-swift/Rewind_Core_ObservationRecord_swift.md) — 2 classes/types, 0 functions
- [`Rewind/Core/ProactiveModels.swift`](api/app-swift/Rewind_Core_ProactiveModels_swift.md) — 6 classes/types, 0 functions
- [`Rewind/Core/ProactiveStorage.swift`](api/app-swift/Rewind_Core_ProactiveStorage_swift.md) — 3 classes/types, 0 functions
- [`Rewind/Core/ProactivityRetirementMigration.swift`](api/app-swift/Rewind_Core_ProactivityRetirementMigration_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/RewindAbandonedVideoChunkRecovery.swift`](api/app-swift/Rewind_Core_RewindAbandonedVideoChunkRecovery_swift.md) — 4 classes/types, 0 functions
- [`Rewind/Core/RewindArtifactGauntlet.swift`](api/app-swift/Rewind_Core_RewindArtifactGauntlet_swift.md) — 3 classes/types, 0 functions
- [`Rewind/Core/RewindCaptureExclusion.swift`](api/app-swift/Rewind_Core_RewindCaptureExclusion_swift.md) — 6 classes/types, 0 functions
- [`Rewind/Core/RewindDatabase+AccountDeletion.swift`](api/app-swift/Rewind_Core_RewindDatabase+AccountDeletion_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/RewindDatabase+Embeddings.swift`](api/app-swift/Rewind_Core_RewindDatabase+Embeddings_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/RewindDatabase.swift`](api/app-swift/Rewind_Core_RewindDatabase_swift.md) — 3 classes/types, 0 functions
- [`Rewind/Core/RewindDatabaseRecovery.swift`](api/app-swift/Rewind_Core_RewindDatabaseRecovery_swift.md) — 3 classes/types, 2 functions
- [`Rewind/Core/RewindModels.swift`](api/app-swift/Rewind_Core_RewindModels_swift.md) — 9 classes/types, 1 functions
- [`Rewind/Core/RewindOCRService.swift`](api/app-swift/Rewind_Core_RewindOCRService_swift.md) — 4 classes/types, 0 functions
- [`Rewind/Core/RewindPalette.swift`](api/app-swift/Rewind_Core_RewindPalette_swift.md) — 3 classes/types, 0 functions
- [`Rewind/Core/RewindRepository.swift`](api/app-swift/Rewind_Core_RewindRepository_swift.md) — 4 classes/types, 0 functions
- [`Rewind/Core/RewindStorage.swift`](api/app-swift/Rewind_Core_RewindStorage_swift.md) — 2 classes/types, 0 functions
- [`Rewind/Core/RewindVideoFrameCursor.swift`](api/app-swift/Rewind_Core_RewindVideoFrameCursor_swift.md) — 3 classes/types, 0 functions
- [`Rewind/Core/StagedTaskStorage.swift`](api/app-swift/Rewind_Core_StagedTaskStorage_swift.md) — 7 classes/types, 0 functions
- [`Rewind/Core/StorageFailureDiagnostics.swift`](api/app-swift/Rewind_Core_StorageFailureDiagnostics_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/TableDocumented.swift`](api/app-swift/Rewind_Core_TableDocumented_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/TaskChatMessageStorage.swift`](api/app-swift/Rewind_Core_TaskChatMessageStorage_swift.md) — 7 classes/types, 0 functions
- [`Rewind/Core/TranscriptionModels.swift`](api/app-swift/Rewind_Core_TranscriptionModels_swift.md) — 15 classes/types, 0 functions
- [`Rewind/Core/TranscriptionStorage.swift`](api/app-swift/Rewind_Core_TranscriptionStorage_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Core/VideoChunkEncoder.swift`](api/app-swift/Rewind_Core_VideoChunkEncoder_swift.md) — 10 classes/types, 0 functions

### `Rewind/Services/`

- [`Rewind/Services/LocalEmbeddingIndexer.swift`](api/app-swift/Rewind_Services_LocalEmbeddingIndexer_swift.md) — 1 classes/types, 3 functions
- [`Rewind/Services/LocalHybridSearch.swift`](api/app-swift/Rewind_Services_LocalHybridSearch_swift.md) — 5 classes/types, 0 functions
- [`Rewind/Services/OCREmbeddingService.swift`](api/app-swift/Rewind_Services_OCREmbeddingService_swift.md) — 2 classes/types, 0 functions
- [`Rewind/Services/PowerMonitor.swift`](api/app-swift/Rewind_Services_PowerMonitor_swift.md) — 1 classes/types, 0 functions
- [`Rewind/Services/RewindIndexer+CaptureExclusion.swift`](api/app-swift/Rewind_Services_RewindIndexer+CaptureExclusion_swift.md) — 2 classes/types, 0 functions
- [`Rewind/Services/RewindIndexer.swift`](api/app-swift/Rewind_Services_RewindIndexer_swift.md) — 5 classes/types, 1 functions
- [`Rewind/Services/RewindScreenSearch.swift`](api/app-swift/Rewind_Services_RewindScreenSearch_swift.md) — 2 classes/types, 0 functions
- [`Rewind/Services/ScreenActivityCursorStore.swift`](api/app-swift/Rewind_Services_ScreenActivityCursorStore_swift.md) — 1 classes/types, 0 functions

### `Rewind/UI/`

- [`Rewind/UI/AppIconView.swift`](api/app-swift/Rewind_UI_AppIconView_swift.md) — 2 classes/types, 0 functions
- [`Rewind/UI/RewindCaptureState.swift`](api/app-swift/Rewind_UI_RewindCaptureState_swift.md) — 1 classes/types, 0 functions
- [`Rewind/UI/RewindCitationFocusState.swift`](api/app-swift/Rewind_UI_RewindCitationFocusState_swift.md) — 4 classes/types, 0 functions
- [`Rewind/UI/RewindHistoryReach.swift`](api/app-swift/Rewind_UI_RewindHistoryReach_swift.md) — 1 classes/types, 0 functions
- [`Rewind/UI/RewindPage+CaptureHealth.swift`](api/app-swift/Rewind_UI_RewindPage+CaptureHealth_swift.md) — 1 classes/types, 0 functions
- [`Rewind/UI/RewindPage.swift`](api/app-swift/Rewind_UI_RewindPage_swift.md) — 2 classes/types, 0 functions
- [`Rewind/UI/RewindPlaybackChrome.swift`](api/app-swift/Rewind_UI_RewindPlaybackChrome_swift.md) — 8 classes/types, 0 functions
- [`Rewind/UI/RewindSearchBar.swift`](api/app-swift/Rewind_UI_RewindSearchBar_swift.md) — 2 classes/types, 0 functions
- [`Rewind/UI/RewindSearchLayout.swift`](api/app-swift/Rewind_UI_RewindSearchLayout_swift.md) — 3 classes/types, 0 functions
- [`Rewind/UI/RewindSurfaceLayout.swift`](api/app-swift/Rewind_UI_RewindSurfaceLayout_swift.md) — 3 classes/types, 0 functions
- [`Rewind/UI/RewindTimelineView.swift`](api/app-swift/Rewind_UI_RewindTimelineView_swift.md) — 11 classes/types, 0 functions
- [`Rewind/UI/RewindTrack.swift`](api/app-swift/Rewind_UI_RewindTrack_swift.md) — 1 classes/types, 1 functions
- [`Rewind/UI/RewindTrackGradient.swift`](api/app-swift/Rewind_UI_RewindTrackGradient_swift.md) — 2 classes/types, 0 functions
- [`Rewind/UI/RewindTrackModel.swift`](api/app-swift/Rewind_UI_RewindTrackModel_swift.md) — 4 classes/types, 0 functions
- [`Rewind/UI/RewindViewModel.swift`](api/app-swift/Rewind_UI_RewindViewModel_swift.md) — 3 classes/types, 0 functions
- [`Rewind/UI/ScreenFrameQuickLook.swift`](api/app-swift/Rewind_UI_ScreenFrameQuickLook_swift.md) — 8 classes/types, 0 functions
- [`Rewind/UI/ScreenshotThumbnailView.swift`](api/app-swift/Rewind_UI_ScreenshotThumbnailView_swift.md) — 4 classes/types, 1 functions
- [`Rewind/UI/SearchResultsFilmstrip.swift`](api/app-swift/Rewind_UI_SearchResultsFilmstrip_swift.md) — 9 classes/types, 0 functions

### `ScreenActivitySyncService.swift/`

- [`ScreenActivitySyncService.swift`](api/app-swift/ScreenActivitySyncService_swift.md) — 5 classes/types, 0 functions

### `ScreenCaptureService.swift/`

- [`ScreenCaptureService.swift`](api/app-swift/ScreenCaptureService_swift.md) — 4 classes/types, 0 functions

### `ScreenRecordingPermissionPolicy.swift/`

- [`ScreenRecordingPermissionPolicy.swift`](api/app-swift/ScreenRecordingPermissionPolicy_swift.md) — 3 classes/types, 0 functions

### `Services/`

- [`Services/AppleMailReaderService.swift`](api/app-swift/Services_AppleMailReaderService_swift.md) — 5 classes/types, 0 functions
- [`Services/AppleScriptRunner.swift`](api/app-swift/Services_AppleScriptRunner_swift.md) — 3 classes/types, 0 functions
- [`Services/ContactsReaderService.swift`](api/app-swift/Services_ContactsReaderService_swift.md) — 4 classes/types, 0 functions
- [`Services/DeviceToolsProbe.swift`](api/app-swift/Services_DeviceToolsProbe_swift.md) — 1 classes/types, 0 functions
- [`Services/EdgeTimelineClient.swift`](api/app-swift/Services_EdgeTimelineClient_swift.md) — 17 classes/types, 0 functions
- [`Services/FullDiskAccessProbe.swift`](api/app-swift/Services_FullDiskAccessProbe_swift.md) — 2 classes/types, 0 functions
- [`Services/KnowledgeGraphToolSupport.swift`](api/app-swift/Services_KnowledgeGraphToolSupport_swift.md) — 5 classes/types, 0 functions
- [`Services/LocalMutationAuthorization.swift`](api/app-swift/Services_LocalMutationAuthorization_swift.md) — 4 classes/types, 0 functions
- [`Services/MessagesReaderService.swift`](api/app-swift/Services_MessagesReaderService_swift.md) — 5 classes/types, 0 functions
- [`Services/MessagesSenderService.swift`](api/app-swift/Services_MessagesSenderService_swift.md) — 4 classes/types, 0 functions
- [`Services/OmiHTTPTransport.swift`](api/app-swift/Services_OmiHTTPTransport_swift.md) — 2 classes/types, 0 functions
- [`Services/QueryTracer.swift`](api/app-swift/Services_QueryTracer_swift.md) — 10 classes/types, 0 functions
- [`Services/SubscriptionEntitlementService.swift`](api/app-swift/Services_SubscriptionEntitlementService_swift.md) — 7 classes/types, 0 functions

### `Services/APIClient/`

- [`Services/APIClient/APIClient+Apps.swift`](api/app-swift/Services_APIClient_APIClient+Apps_swift.md) — 23 classes/types, 0 functions
- [`Services/APIClient/APIClient+AssistantVoice.swift`](api/app-swift/Services_APIClient_APIClient+AssistantVoice_swift.md) — 8 classes/types, 0 functions
- [`Services/APIClient/APIClient+CSAT.swift`](api/app-swift/Services_APIClient_APIClient+CSAT_swift.md) — 5 classes/types, 0 functions
- [`Services/APIClient/APIClient+ChatSessions.swift`](api/app-swift/Services_APIClient_APIClient+ChatSessions_swift.md) — 9 classes/types, 0 functions
- [`Services/APIClient/APIClient+ConversationDelete.swift`](api/app-swift/Services_APIClient_APIClient+ConversationDelete_swift.md) — 1 classes/types, 0 functions
- [`Services/APIClient/APIClient+ConversationModels.swift`](api/app-swift/Services_APIClient_APIClient+ConversationModels_swift.md) — 40 classes/types, 0 functions
- [`Services/APIClient/APIClient+DailySummaries.swift`](api/app-swift/Services_APIClient_APIClient+DailySummaries_swift.md) — 20 classes/types, 0 functions
- [`Services/APIClient/APIClient+DataExport.swift`](api/app-swift/Services_APIClient_APIClient+DataExport_swift.md) — 2 classes/types, 0 functions
- [`Services/APIClient/APIClient+DesktopPrompts.swift`](api/app-swift/Services_APIClient_APIClient+DesktopPrompts_swift.md) — 4 classes/types, 0 functions
- [`Services/APIClient/APIClient+DesktopUsage.swift`](api/app-swift/Services_APIClient_APIClient+DesktopUsage_swift.md) — 3 classes/types, 0 functions
- [`Services/APIClient/APIClient+GoalModels.swift`](api/app-swift/Services_APIClient_APIClient+GoalModels_swift.md) — 9 classes/types, 0 functions
- [`Services/APIClient/APIClient+HomeFailurePlacement.swift`](api/app-swift/Services_APIClient_APIClient+HomeFailurePlacement_swift.md) — 3 classes/types, 0 functions
- [`Services/APIClient/APIClient+KnowledgeGraph.swift`](api/app-swift/Services_APIClient_APIClient+KnowledgeGraph_swift.md) — 14 classes/types, 0 functions
- [`Services/APIClient/APIClient+Memories.swift`](api/app-swift/Services_APIClient_APIClient+Memories_swift.md) — 53 classes/types, 0 functions
- [`Services/APIClient/APIClient+MemoryDelete.swift`](api/app-swift/Services_APIClient_APIClient+MemoryDelete_swift.md) — 1 classes/types, 0 functions
- [`Services/APIClient/APIClient+Messages.swift`](api/app-swift/Services_APIClient_APIClient+Messages_swift.md) — 17 classes/types, 0 functions
- [`Services/APIClient/APIClient+People.swift`](api/app-swift/Services_APIClient_APIClient+People_swift.md) — 27 classes/types, 0 functions
- [`Services/APIClient/APIClient+Persona.swift`](api/app-swift/Services_APIClient_APIClient+Persona_swift.md) — 10 classes/types, 0 functions
- [`Services/APIClient/APIClient+Referrals.swift`](api/app-swift/Services_APIClient_APIClient+Referrals_swift.md) — 3 classes/types, 0 functions
- [`Services/APIClient/APIClient+ScreenFrames.swift`](api/app-swift/Services_APIClient_APIClient+ScreenFrames_swift.md) — 3 classes/types, 0 functions
- [`Services/APIClient/APIClient+Settings.swift`](api/app-swift/Services_APIClient_APIClient+Settings_swift.md) — 68 classes/types, 0 functions
- [`Services/APIClient/APIClient+SummaryTasks.swift`](api/app-swift/Services_APIClient_APIClient+SummaryTasks_swift.md) — 1 classes/types, 0 functions
- [`Services/APIClient/APIClient+TaskCatalog.swift`](api/app-swift/Services_APIClient_APIClient+TaskCatalog_swift.md) — 20 classes/types, 0 functions
- [`Services/APIClient/APIClient+Tools.swift`](api/app-swift/Services_APIClient_APIClient+Tools_swift.md) — 15 classes/types, 0 functions
- [`Services/APIClient/AppSetupURL.swift`](api/app-swift/Services_APIClient_AppSetupURL_swift.md) — 1 classes/types, 0 functions
- [`Services/APIClient/ConversationProjectionRendering.swift`](api/app-swift/Services_APIClient_ConversationProjectionRendering_swift.md) — 5 classes/types, 0 functions

### `SignInView.swift/`

- [`SignInView.swift`](api/app-swift/SignInView_swift.md) — 2 classes/types, 0 functions

### `SingleInstanceGuard.swift/`

- [`SingleInstanceGuard.swift`](api/app-swift/SingleInstanceGuard_swift.md) — 2 classes/types, 0 functions

### `SiriIntegration/`

- [`SiriIntegration/SiriDevProbe.swift`](api/app-swift/SiriIntegration_SiriDevProbe_swift.md) — 1 classes/types, 0 functions
- [`SiriIntegration/SiriDonations.swift`](api/app-swift/SiriIntegration_SiriDonations_swift.md) — 1 classes/types, 0 functions
- [`SiriIntegration/SiriEntities.swift`](api/app-swift/SiriIntegration_SiriEntities_swift.md) — 16 classes/types, 0 functions
- [`SiriIntegration/SiriIndexHooks.swift`](api/app-swift/SiriIntegration_SiriIndexHooks_swift.md) — 3 classes/types, 0 functions
- [`SiriIntegration/SiriIndexLifecycle.swift`](api/app-swift/SiriIntegration_SiriIndexLifecycle_swift.md) — 1 classes/types, 0 functions
- [`SiriIntegration/SiriIndexScope.swift`](api/app-swift/SiriIntegration_SiriIndexScope_swift.md) — 2 classes/types, 0 functions
- [`SiriIntegration/SiriIndexer.swift`](api/app-swift/SiriIntegration_SiriIndexer_swift.md) — 7 classes/types, 0 functions
- [`SiriIntegration/SiriIntegrationSettings.swift`](api/app-swift/SiriIntegration_SiriIntegrationSettings_swift.md) — 7 classes/types, 0 functions
- [`SiriIntegration/SiriIntentService.swift`](api/app-swift/SiriIntegration_SiriIntentService_swift.md) — 5 classes/types, 0 functions
- [`SiriIntegration/SiriIntents.swift`](api/app-swift/SiriIntegration_SiriIntents_swift.md) — 16 classes/types, 0 functions
- [`SiriIntegration/SiriMemoryCacheWriter.swift`](api/app-swift/SiriIntegration_SiriMemoryCacheWriter_swift.md) — 1 classes/types, 0 functions
- [`SiriIntegration/SiriMemoryExpirySchema.swift`](api/app-swift/SiriIntegration_SiriMemoryExpirySchema_swift.md) — 1 classes/types, 0 functions
- [`SiriIntegration/SiriMemoryStorageQueries.swift`](api/app-swift/SiriIntegration_SiriMemoryStorageQueries_swift.md) — 1 classes/types, 0 functions
- [`SiriIntegration/SiriNavigation.swift`](api/app-swift/SiriIntegration_SiriNavigation_swift.md) — 7 classes/types, 0 functions
- [`SiriIntegration/SiriViewAnnotations.swift`](api/app-swift/SiriIntegration_SiriViewAnnotations_swift.md) — 1 classes/types, 0 functions

### `Sound/`

- [`Sound/OmiUISound.swift`](api/app-swift/Sound_OmiUISound_swift.md) — 3 classes/types, 0 functions

### `SpatialOverlay/`

- [`SpatialOverlay/SpatialOverlayCore.swift`](api/app-swift/SpatialOverlay_SpatialOverlayCore_swift.md) — 13 classes/types, 0 functions
- [`SpatialOverlay/SpatialOverlayDogfood.swift`](api/app-swift/SpatialOverlay_SpatialOverlayDogfood_swift.md) — 3 classes/types, 0 functions
- [`SpatialOverlay/SpatialOverlayGeometry.swift`](api/app-swift/SpatialOverlay_SpatialOverlayGeometry_swift.md) — 2 classes/types, 0 functions
- [`SpatialOverlay/SpatialOverlayRenderGeometry.swift`](api/app-swift/SpatialOverlay_SpatialOverlayRenderGeometry_swift.md) — 1 classes/types, 0 functions
- [`SpatialOverlay/SpatialOverlayResolver.swift`](api/app-swift/SpatialOverlay_SpatialOverlayResolver_swift.md) — 8 classes/types, 0 functions

### `Startup/`

- [`Startup/AppInstaller.swift`](api/app-swift/Startup_AppInstaller_swift.md) — 1 classes/types, 0 functions
- [`Startup/OmiFontRegistration.swift`](api/app-swift/Startup_OmiFontRegistration_swift.md) — 1 classes/types, 0 functions
- [`Startup/StartupSystemMaintenancePolicy.swift`](api/app-swift/Startup_StartupSystemMaintenancePolicy_swift.md) — 2 classes/types, 0 functions
- [`Startup/StartupWarmupPolicy.swift`](api/app-swift/Startup_StartupWarmupPolicy_swift.md) — 7 classes/types, 0 functions
- [`Startup/StrayTypingRouter.swift`](api/app-swift/Startup_StrayTypingRouter_swift.md) — 5 classes/types, 2 functions
- [`Startup/UnhandledKeystrokeSink.swift`](api/app-swift/Startup_UnhandledKeystrokeSink_swift.md) — 1 classes/types, 0 functions

### `StartupWarmupCoordinator.swift/`

- [`StartupWarmupCoordinator.swift`](api/app-swift/StartupWarmupCoordinator_swift.md) — 1 classes/types, 0 functions

### `Stores/`

- [`Stores/APIClient+Tasks.swift`](api/app-swift/Stores_APIClient+Tasks_swift.md) — 13 classes/types, 0 functions
- [`Stores/DashboardTaskRefreshPolicy.swift`](api/app-swift/Stores_DashboardTaskRefreshPolicy_swift.md) — 5 classes/types, 0 functions
- [`Stores/DashboardTaskRefreshService.swift`](api/app-swift/Stores_DashboardTaskRefreshService_swift.md) — 1 classes/types, 0 functions
- [`Stores/TaskRecurrenceDatePolicy.swift`](api/app-swift/Stores_TaskRecurrenceDatePolicy_swift.md) — 1 classes/types, 0 functions
- [`Stores/TasksStore+BulkSelection.swift`](api/app-swift/Stores_TasksStore+BulkSelection_swift.md) — 2 classes/types, 0 functions
- [`Stores/TasksStore+CanonicalTask.swift`](api/app-swift/Stores_TasksStore+CanonicalTask_swift.md) — 1 classes/types, 0 functions
- [`Stores/TasksStore.swift`](api/app-swift/Stores_TasksStore_swift.md) — 12 classes/types, 0 functions
- [`Stores/UnsyncedTaskCreateProjection.swift`](api/app-swift/Stores_UnsyncedTaskCreateProjection_swift.md) — 2 classes/types, 0 functions
- [`Stores/UnsyncedTaskSyncOperations.swift`](api/app-swift/Stores_UnsyncedTaskSyncOperations_swift.md) — 1 classes/types, 0 functions

### `SystemAudioCaptureService.swift/`

- [`SystemAudioCaptureService.swift`](api/app-swift/SystemAudioCaptureService_swift.md) — 2 classes/types, 0 functions

### `TaskActionItem.swift/`

- [`TaskActionItem.swift`](api/app-swift/TaskActionItem_swift.md) — 2 classes/types, 0 functions

### `Telemetry/`

- [`Telemetry/BetaEnhancedDiagnosticsConfiguration.swift`](api/app-swift/Telemetry_BetaEnhancedDiagnosticsConfiguration_swift.md) — 1 classes/types, 0 functions
- [`Telemetry/ClientTelemetryFlags.swift`](api/app-swift/Telemetry_ClientTelemetryFlags_swift.md) — 3 classes/types, 0 functions
- [`Telemetry/ClientTelemetryHTTP.swift`](api/app-swift/Telemetry_ClientTelemetryHTTP_swift.md) — 2 classes/types, 0 functions
- [`Telemetry/ClientTelemetryModels.swift`](api/app-swift/Telemetry_ClientTelemetryModels_swift.md) — 9 classes/types, 0 functions
- [`Telemetry/ClientTelemetryParity.swift`](api/app-swift/Telemetry_ClientTelemetryParity_swift.md) — 1 classes/types, 0 functions
- [`Telemetry/ClientTelemetryShadow.swift`](api/app-swift/Telemetry_ClientTelemetryShadow_swift.md) — 1 classes/types, 0 functions
- [`Telemetry/ClientTelemetryStore.swift`](api/app-swift/Telemetry_ClientTelemetryStore_swift.md) — 1 classes/types, 0 functions
- [`Telemetry/ClientTelemetryTransport.swift`](api/app-swift/Telemetry_ClientTelemetryTransport_swift.md) — 1 classes/types, 0 functions
- [`Telemetry/PostHogFlagRequestBlocker.swift`](api/app-swift/Telemetry_PostHogFlagRequestBlocker_swift.md) — 1 classes/types, 0 functions

### `Theme/`

- [`Theme/InkGlass.swift`](api/app-swift/Theme_InkGlass_swift.md) — 1 classes/types, 0 functions
- [`Theme/InkGlassTransparency.swift`](api/app-swift/Theme_InkGlassTransparency_swift.md) — 1 classes/types, 0 functions
- [`Theme/InkType.swift`](api/app-swift/Theme_InkType_swift.md) — 4 classes/types, 0 functions
- [`Theme/OmiColors.swift`](api/app-swift/Theme_OmiColors_swift.md) — 1 classes/types, 0 functions
- [`Theme/OmiFont.swift`](api/app-swift/Theme_OmiFont_swift.md) — 6 classes/types, 0 functions
- [`Theme/OmiMotion.swift`](api/app-swift/Theme_OmiMotion_swift.md) — 1 classes/types, 0 functions
- [`Theme/OmiTextEditor.swift`](api/app-swift/Theme_OmiTextEditor_swift.md) — 0 classes/types, 4 functions
- [`Theme/SecondBrainTokens.swift`](api/app-swift/Theme_SecondBrainTokens_swift.md) — 2 classes/types, 0 functions

### `TierManager.swift/`

- [`TierManager.swift`](api/app-swift/TierManager_swift.md) — 2 classes/types, 0 functions

### `TranscriptionRetryService.swift/`

- [`TranscriptionRetryService.swift`](api/app-swift/TranscriptionRetryService_swift.md) — 1 classes/types, 0 functions

### `TranscriptionService.swift/`

- [`TranscriptionService.swift`](api/app-swift/TranscriptionService_swift.md) — 10 classes/types, 0 functions

### `TrialBannerService.swift/`

- [`TrialBannerService.swift`](api/app-swift/TrialBannerService_swift.md) — 2 classes/types, 0 functions

### `UpdateRelaunchWindowPolicy.swift/`

- [`UpdateRelaunchWindowPolicy.swift`](api/app-swift/UpdateRelaunchWindowPolicy_swift.md) — 3 classes/types, 0 functions

### `Updater/`

- [`Updater/UpdateInstallActivity.swift`](api/app-swift/Updater_UpdateInstallActivity_swift.md) — 1 classes/types, 0 functions
- [`Updater/UpdaterCheckTelemetry.swift`](api/app-swift/Updater_UpdaterCheckTelemetry_swift.md) — 6 classes/types, 0 functions

### `UpdaterViewModel.swift/`

- [`UpdaterViewModel.swift`](api/app-swift/UpdaterViewModel_swift.md) — 8 classes/types, 0 functions

### `UsageLimitPopupView.swift/`

- [`UsageLimitPopupView.swift`](api/app-swift/UsageLimitPopupView_swift.md) — 1 classes/types, 0 functions

### `VADGateService.swift/`

- [`VADGateService.swift`](api/app-swift/VADGateService_swift.md) — 6 classes/types, 0 functions

### `ViewExporter.swift/`

- [`ViewExporter.swift`](api/app-swift/ViewExporter_swift.md) — 1 classes/types, 0 functions

### `ViewModelContainer.swift/`

- [`ViewModelContainer.swift`](api/app-swift/ViewModelContainer_swift.md) — 1 classes/types, 0 functions

### `VoiceTurnDomain/`

- [`VoiceTurnDomain/VoiceTurnStateMachine.swift`](api/app-swift/VoiceTurnDomain_VoiceTurnStateMachine_swift.md) — 3 classes/types, 0 functions

### `WAL/`

- [`WAL/StorageSyncService.swift`](api/app-swift/WAL_StorageSyncService_swift.md) — 3 classes/types, 0 functions
- [`WAL/StorageSyncView.swift`](api/app-swift/WAL_StorageSyncView_swift.md) — 2 classes/types, 0 functions
- [`WAL/WALCloudSyncLogic.swift`](api/app-swift/WAL_WALCloudSyncLogic_swift.md) — 1 classes/types, 0 functions
- [`WAL/WALService.swift`](api/app-swift/WAL_WALService_swift.md) — 6 classes/types, 3 functions
- [`WAL/WALSyncReconciler.swift`](api/app-swift/WAL_WALSyncReconciler_swift.md) — 1 classes/types, 0 functions
- [`WAL/WifiSyncService.swift`](api/app-swift/WAL_WifiSyncService_swift.md) — 2 classes/types, 0 functions

### `WakeWord/`

- [`WakeWord/WakeWordSegmentParser.swift`](api/app-swift/WakeWord_WakeWordSegmentParser_swift.md) — 3 classes/types, 0 functions
- [`WakeWord/WakeWordService.swift`](api/app-swift/WakeWord_WakeWordService_swift.md) — 3 classes/types, 0 functions

### `WhatsNewToast.swift/`

- [`WhatsNewToast.swift`](api/app-swift/WhatsNewToast_swift.md) — 2 classes/types, 0 functions
