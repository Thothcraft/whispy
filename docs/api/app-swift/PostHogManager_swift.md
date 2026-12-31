# `PostHogManager.swift`

<small>`PostHogManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/PostHogManager.swift)</small>

## class `PostHogManager`

### `initialize()`

Initialize PostHog with analytics

### `identify()`

Identify the current user after sign-in

### `setUserProperties(_ properties: [String: Any])`

Set person properties in one identify call.

### `track(_ eventName: String, properties: [String: Any]? = nil)`

Track an event with optional properties

### `screen(_ screenName: String, properties: [String: Any]? = nil)`

Track a screen view

### `optIn()`

Opt in to tracking

### `optOut()`

Opt out of tracking

### `reset()`

Reset the user (call on sign out)

### `isFeatureEnabled(_ flag: String)`

Check if a feature flag is enabled

### `getFeatureFlag(_ flag: String)`

Get feature flag value

### `getFeatureFlagPayload(_ flag: String)`

Get the JSON payload configured on a feature flag

### `screenTaskFrameTerminal(ownerID: String?, properties: [String: Any])`

### `screenTaskDeliveryCompleted(ownerID: String, completion: ScreenTaskDeliveryCompletion, deferred: Bool)`

### `reloadFeatureFlags()`

Reload feature flags

## extension `PostHogManager`

### `onboardingStepCompleted(step: Int, stepName: String)`

### `onboardingCompleted()`

### `signInStarted(provider: String)`

### `signInCompleted(provider: String)`

### `signInFailed(provider: String, error: String, errorClass: String? = nil)`

### `authFlowEvent(_ eventName: String, properties: [String: Any])`

### `signedOut()`

### `transcriptionStarted(attemptId: String? = nil, mode: String? = nil, intent: String? = nil)`

### `transcriptionStopped(wordCount: Int, attemptId: String? = nil, reason: String? = nil)`

### `captureAttemptOutcome(properties: [String: Any])`

### `callAppAudioSummary(_ summary: CallAppAudioSummary)`

One local day's per-bundle call-audio counts. `track` already drops the
event when analytics is uninitialized or the user has opted out.

### `permissionRequested(permission: String, extraProperties: [String: Any] = [:])`

### `permissionGranted(permission: String, extraProperties: [String: Any] = [:])`

### `permissionDenied(permission: String, extraProperties: [String: Any] = [:])`

### `permissionSkipped(permission: String, extraProperties: [String: Any] = [:])`

### `screenCaptureBrokenDetected()`

Track when ScreenCaptureKit broken state is detected

### `screenCaptureResetClicked(source: String)`

Track when user clicks reset button or notification

### `screenCaptureResetCompleted(success: Bool)`

Track when screen capture reset completes

### `notificationRepairTriggered(reason: String, previousStatus: String, currentStatus: String)`

### `appLaunched()`

### `firstLaunch(diagnostics: [String: Any])`

Track first launch with comprehensive system diagnostics

### `pageViewed(_ pageName: String)`

### `conversationProcessingCompleted(conversationId _: String, elapsedSeconds: Int, outcome: String)`

### `conversationProcessingStalled(conversationId _: String, elapsedSeconds: Int)`

### `memoryDeleted(conversationId: String)`

### `memoryShareButtonClicked(conversationId: String)`

### `memoryListItemClicked(conversationId: String)`

### `chatMessageSent(messageLength: Int, hasSelectedAppContext: Bool = false, source: String)`

### `searchQueryEntered(properties: [String: Any])`

### `searchBarFocused(properties: [String: Any])`

### `searchResultOpened(properties: [String: Any])`

### `conversationOpenedFromSearch(properties: [String: Any])`

### `settingsPageOpened()`

### `deleteAccountClicked()`

### `deleteAccountConfirmed()`

### `deleteAccountCancelled()`

### `tabChanged(tabName: String)`

### `conversationDetailOpened(conversationId: String)`

### `chatAppSelected(appId: String?, appName: String?)`

### `chatCleared()`

### `conversationReprocessed(conversationId: String, appId: String)`

### `conversationReprocessedDefault(conversationId: String)`

Reprocess fired without a specific app (one-tap row affordance for
untitled/failed conversations). Separate event so we can distinguish
from the existing "reprocess-with-app" funnel in product metrics.

### `settingToggled(setting: String, enabled: Bool)`

### `languageChanged(language: String)`

### `launchAtLoginChanged(enabled: Bool, source: String)`

### `feedbackOpened()`

### `feedbackSubmitted(feedbackLength: Int)`

### `desktopRatingSubmitted(rating: Int, revision: Int? = nil)`

### `rewindSearchPerformed(queryLength: Int)`

### `rewindScreenshotViewed(timestamp: Date)`

### `ffmpegResolved(source: String, path: String)`

### `rewindTimelineNavigated(direction: String)`

### `taskIntelligenceAttribution(_ event: TaskIntelligenceAttributionEvent)`

### `proactiveTaskGateEvaluated(_ trace: TaskInterruptionGateTrace)`

### `taskPromoted(taskCount: Int)`

### `taskCompleted(source: String?)`

### `taskDeleted(source: String?)`

### `taskAdded()`

### `memoryExtracted(memoryCount: Int)`

### `memoryAssistantSettingChanged(setting: MemoryAssistantTelemetry.Setting, value: Bool)`

Emitted on a user-initiated persisted change to one of the two MemoryAssistant
settings that gate analysis (`enabled`, `notifications_enabled`). Makes the true
activation denominator (monitoring users who also enabled memory notifications)
measurable. Closed schema only — bounded `setting` + boolean `value`.

### `suggestionAssistantSettingChanged(setting: SuggestionAssistantTelemetry.Setting, value: Bool)`

### `suggestionAssistantGateOutcome(_ outcome: SuggestionAssistantTelemetry.GateOutcome)`

### `appEnabled(appId: String, appName: String)`

### `appDisabled(appId: String, appName: String)`

### `appDetailViewed(appId: String, appName: String)`

### `updateAvailable(version: String, context: UpdateAnalyticsContext, item: UpdateItemAnalytics)`

### `updateInstallStarted(attempt: UpdateInstallAttempt)`

### `updateCheckFailed(diagnostics: UpdateFailureDiagnostics)`

### `notificationWillPresent(notificationId: String, title: String)`

### `notificationDelegateReady()`

### `menuBarOpened()`

### `menuBarActionClicked(action: String)`

### `tierChanged(tier: Int, reason: String)`

### `chatBridgeModeChanged(from oldMode: String, to newMode: String)`

### `allSettingsStateTracked(properties: [String: Any])`

Comprehensive all-settings snapshot (fired on app launch, at most once per day)
