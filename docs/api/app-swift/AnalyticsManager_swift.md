# `AnalyticsManager.swift`

<small>`AnalyticsManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AnalyticsManager.swift)</small>

## enum `NotificationDismissalKind : String, CaseIterable, Sendable`

Closed reason a presented notification left the screen. Auto-hide and explicit
close must not share a single "dismissed" bucket — that made engagement
unreadable (expiry counted as a user dismiss).

## enum `FloatingBarQuerySource : String, CaseIterable, Sendable`

Closed source for `floating_bar_query_sent`. Historical events omit this
property; dashboards that need continuity with that volume should filter
`source=typed`.

## class `AnalyticsManager`

### `initialize()`

### `identify()`

### `reset()`

### `optInTracking()`

### `optOutTracking()`

### `onboardingStepCompleted(step: Int, stepName: String)`

### `onboardingHowDidYouHear(source: String)`

### `onboardingCompleted()`

### `onboardingChatToolUsed(tool: String, properties: [String: Any] = [:])`

### `onboardingChatMessage(role: String, step: String)`

### `signInStarted(provider: String)`

### `signInCompleted(provider: String)`

### `signInFailed(provider: String, error: String, errorClass: String? = nil)`

### `authFlowEvent(_ eventName: String, properties: [String: Any])`

### `signedOut()`

### `monitoringStarted(sessionID: String)`

### `monitoringStopped(summary: MonitoringSummary)`

### `monitoringSessionRecovered(_ outcome: MonitoringSessionRecovery.Outcome)`

Emits the missing `Monitoring Stopped` for a session recovered from disk
at launch (crash or quit — see `MonitoringSessionRecovery`). Shares the
`Monitoring Stopped` event name with a live stop; `duration_source`
(`recovered_clean` / `recovered_heartbeat`) is what distinguishes a
recovered row in analysis.

### `recoverMonitoringSessionIfNeeded()`

Recovers a monitoring session that never got to emit its live
`Monitoring Stopped` — either the app quit (`applicationWillTerminate`
stamped `endedAt`/`endReason` synchronously; there is no synchronous
PostHog flush available at terminate time) or crashed outright (no
stamp at all; the last heartbeat is the only evidence). Call once at
launch, adjacent to `detectAndReportCrash()`.

Ownership is enforced in the store, not here: a rewind-only process reads
nil and writes nothing, so this is a no-op there without needing its own
launch-mode check. See `MonitoringSessionDefaultsStore.shared`.

### `transcriptionStarted(attemptId: String? = nil, mode: String? = nil, intent: String? = nil)`

### `transcriptionStopped(wordCount: Int, attemptId: String? = nil, reason: String? = nil)`

### `captureAttemptPendingOutcome(attemptId: String)`

Mid-flight process death discovered by next-run crash recovery: only the
persisted join key is knowable, so the payload is deliberately minimal.

### `permissionRequested(permission: String, extraProperties: [String: Any] = [:])`

### `permissionGranted(permission: String, extraProperties: [String: Any] = [:])`

### `permissionDenied(permission: String, extraProperties: [String: Any] = [:])`

### `permissionSkipped(permission: String, extraProperties: [String: Any] = [:])`

### `deviceConnected(device: BtDevice)`

### `deviceDisconnected()`

### `screenCaptureBrokenDetected()`

Report when ScreenCaptureKit broken state is detected (TCC granted but capture failing).

### `screenCaptureResetClicked(source: String)`

Track when user clicks reset button or notification to reset screen capture

### `screenCaptureResetCompleted(success: Bool)`

Track when screen capture reset completes (success or failure)

### `notificationRepairTriggered(reason: String, previousStatus: String, currentStatus: String)`

Track when notification repair is triggered (auto-repair or error-triggered)

### `detectAndReportCrash()`

Detect if the previous session crashed (no clean exit) and report to PostHog.
Must be called AFTER analytics initialization but BEFORE appLaunched().

### `appLaunched()`

### `trackFirstLaunchIfNeeded()`

Track first launch with comprehensive system diagnostics
This only fires once per installation

### `memoryDeleted(conversationId: String)`

### `memoryShareButtonClicked(conversationId: String)`

### `shareAction(category: String, properties: [String: Any] = [:])`

### `memoryListItemClicked(conversationId: String)`

### `desktopRatingSubmitted(rating: Int, revision: Int? = nil)`

### `desktopPromptShown(promptId: String, promptType: String)`

### `desktopPromptAnswered(promptId: String, promptType: String, value: String)`

### `desktopPromptDismissed(promptId: String, promptType: String)`

### `settingsPageOpened()`

### `pageViewed(_ pageName: String)`

### `deleteAccountClicked()`

### `deleteAccountConfirmed()`

### `deleteAccountCancelled()`

### `tabChanged(tabName: String)`

### `conversationDetailOpened(conversationId: String)`

### `chatAppSelected(appId: String?, appName: String?)`

### `chatCleared()`

### `messageRated(rating: Int, surface: String = "text")`

### `chatFirst(_ event: ChatFirstAnalyticsEvent)`

Sends a Chat-first event only after its closed, content-free mapper has
produced the payload. Views must use this typed entry point instead of a
generic PostHog event so rich controls cannot leak user text or IDs.

### `chatQueryTelemetry(_ event: ChatQueryTelemetryEvent)`

### `claudeOAuthBrowserOpened(harness: String, bridgeMode: String)`

### `claudeOAuthCallbackTimeout(harness: String, bridgeMode: String)`

### `claudeOAuthCallbackReceived(harness: String, bridgeMode: String)`

### `chatToolCallCompleted(toolName: String, durationMs: Int, outcome: String)`

Track individual tool calls made by the Claude agent.

Fires for every terminal status, not only success — a failed tool call
previously emitted nothing, so tool reliability was unmeasurable. Filter
on `outcome == "completed"` for the pre-existing success-only meaning.

### `conversationReprocessed(conversationId: String, appId: String)`

### `conversationReprocessedDefault(conversationId: String)`

### `settingToggled(setting: String, enabled: Bool)`

### `languageChanged(language: String)`

### `launchAtLoginChanged(enabled: Bool, source: String)`

Track when launch at login state changes
- Parameters:
- enabled: New state
- source: What triggered the change (user, migration, onboarding)

### `feedbackOpened()`

### `feedbackSubmitted(feedbackLength: Int)`

### `desktopHealthEvent(name: String, properties: [String: Any])`

### `rewindSearchPerformed(queryLength: Int)`

### `rewindScreenshotViewed(timestamp: Date)`

### `rewindTimelineNavigated(direction: String)`

### `taskExtracted(taskCount: Int)`

### `taskIntelligenceAttribution(_ event: TaskIntelligenceAttributionEvent)`

### `proactiveTaskGateEvaluated(_ trace: TaskInterruptionGateTrace)`

### `taskPromoted(taskCount: Int)`

### `taskCompleted(source: String?)`

### `taskDeleted(source: String?)`

### `taskAdded()`

### `memoryExtracted(memoryCount: Int)`

### `memoryAssistantSettingChanged(setting: MemoryAssistantTelemetry.Setting, value: Bool)`

Proactive MemoryAssistant setting change (the activation denominator). See
`MemoryAssistantTelemetry.Setting`. Emitted only on a real persisted change.

### `suggestionAssistantSettingChanged(setting: SuggestionAssistantTelemetry.Setting, value: Bool)`

### `suggestionAssistantGateOutcome(_ outcome: SuggestionAssistantTelemetry.GateOutcome)`

### `appEnabled(appId: String, appName: String)`

Record one terminal outcome for a generated Advice item. The bounded recent-ID window
absorbs racing presentation callbacks without allowing process-lifetime growth.

### `appDisabled(appId: String, appName: String)`

### `appDetailViewed(appId: String, appName: String)`

### `updateInstallStarted(attempt: UpdateInstallAttempt)`

### `updateCheckFailed(diagnostics: UpdateFailureDiagnostics)`

### `notificationWillPresent(notificationId: String, title: String)`

### `notificationDelegateReady()`

### `menuBarOpened()`

Track when user opens the menu bar dropdown

### `menuBarActionClicked(action: String)`

Track when user clicks an action in the menu bar

### `tierChanged(tier: Int, reason: String)`

### `chatBridgeModeChanged(from oldMode: String, to newMode: String)`

### `floatingBarToggled(visible: Bool, source: String)`

Track when the floating bar is toggled visible/hidden

### `floatingBarAskOmiOpened(source: String)`

Track when Ask OMI is opened (AI input panel shown)

### `floatingBarAskOmiClosed()`

Track when the AI conversation is closed

### `floatingBarPTTStarted(mode: String)`

Track when push-to-talk starts listening

### `knowledgeGraphBuildStarted(filesIndexed: Int, hadExistingGraph: Bool)`

Track when knowledge graph generation starts during onboarding

### `knowledgeGraphBuildFailed(reason: String, pollAttempts: Int, filesIndexed: Int)`

Track when knowledge graph generation fails or times out empty

### `paywallOpened(source: String, currentPlan: String)`

### `upgradePlanSelected(plan: String, billingInterval: String, source: String)`

### `upgradeSucceeded(plan: String, billingInterval: String)`

### `upgradeCancelled()`

## enum `SubscriptionFunnelWire`
