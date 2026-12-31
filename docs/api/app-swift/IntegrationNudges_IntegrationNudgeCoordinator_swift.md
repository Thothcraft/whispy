# `IntegrationNudgeCoordinator.swift`

<small>`IntegrationNudges/IntegrationNudgeCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/IntegrationNudges/IntegrationNudgeCoordinator.swift)</small>

## class `IntegrationNudgeCoordinator`

### `start()`

### `stop()`

### `handleActivation(bundleIdentifier: String?, appName: String?)`

### `evaluate(bundleIdentifier: String, appName: String?)`

### `acceptPresentedNudge(telemetryID: String, triggerID: String)`

The user accepted. Open the real connector sheet — the same one the Apps
tab opens — rather than a nudge-only connect path that could drift.

### `snoozePresentedNudge(telemetryID: String, triggerID: String)`

"Not now" — snooze this integration.

### `dismissPresentedNudgeForever(telemetryID: String, triggerID: String)`

"Don't show again" — opt this integration out permanently.

### `noteConnected(route: IntegrationNudgeRoute)`

Called when a connector finishes connecting, from any surface, so a later
disconnect can start the pitch over instead of finding a spent budget.

## struct `Environment`

The app-wide switches a nudge decision depends on, read together at
decision time. Grouped and injected so the coordinator's own rules can be
tested without mutating `UserDefaults.standard` — which is shared process
state that would leak between tests.

## enum `Outcome : Equatable`

What one evaluation concluded, and whether re-checking this window could
still change the answer.
