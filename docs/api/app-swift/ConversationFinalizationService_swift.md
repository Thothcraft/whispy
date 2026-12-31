# `ConversationFinalizationService.swift`

<small>`ConversationFinalizationService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ConversationFinalizationService.swift)</small>

## actor `ConversationFinalizationService`

### `setAPIClientForTesting(_ client: APIClient?)`

### `setLocalProjectionHooksForTesting(_ hooks: LocalProjectionTestHooks?)`

### `setNetworkReachabilityForTesting(_ probe: (@Sendable () async -> Bool)?)`

### `setClockForTesting(_ clock: (@Sendable () -> Date)?)`

### `setScreenEvidencePassForTesting(_ pass: MeetingScreenEvidencePass?)`

### `setMeetingContextSyncForTesting(_ sync: (@Sendable (DateInterval) async -> Void)?)`

Replaces the calendar/on-device identity upload so a test can observe its order.

### `recoverPendingFinalizations()`

## struct `ExhaustedCloudReconciliationOutcome : Equatable`

## enum `CloudReconciliationExhaustionAction : Equatable`

## extension `Notification .Name`

## struct `LocalProjectionTestHooks : Sendable`

Test seam for S11 attach. Production reads the client flag, S13
entitlement cache, live thermal state, and the GRDB summarizer.

## struct `ConversationCreatedTelemetry : Equatable, Sendable`

## struct `MeetingCompletionNotification : Sendable, Equatable`

## struct `ReconciliationFailureDiagnostics`
