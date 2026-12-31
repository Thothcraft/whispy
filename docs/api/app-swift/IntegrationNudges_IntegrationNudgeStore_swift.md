# `IntegrationNudgeStore.swift`

<small>`IntegrationNudges/IntegrationNudgeStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/IntegrationNudges/IntegrationNudgeStore.swift)</small>

## class `IntegrationNudgeStore`

### `state(for telemetryID: String, now: Date = Date())`

### `lastAnyNudgeAt(now: Date = Date())`

### `nudgesInCurrentDay(now: Date)`

Deliveries inside the trailing day window. Stored as raw timestamps rather
than a counter plus a reset date so the window rolls continuously — a
counter keyed to calendar days would let two nudges at 23:58 be followed
immediately by two more at 00:01.

### `recordDelivery(telemetryID: String, now: Date)`

### `recordSnooze(telemetryID: String, now: Date)`

### `recordOptOut(telemetryID: String, now: Date = Date())`

### `recordConnected(telemetryID: String, now: Date = Date())`

### `resetAll(telemetryIDs: [String] = IntegrationNudgeCatalog.allTelemetryIDs)`

Clears every nudge record for the current owner. Backs the Settings
"Show integration suggestions again" affordance, so a user who dismissed
everything early can get the pitches back without editing defaults.
