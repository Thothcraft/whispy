# `DesktopUsageDailyReporter.swift`

<small>`ProactiveAssistants/Services/DesktopUsageDailyReporter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/DesktopUsageDailyReporter.swift)</small>

## struct `DesktopUsageAccumulator : Codable, Equatable, Sendable`

## class `DesktopUsageDailyReporter`

### `start(isWatching: @escaping () -> Bool, isListening: @escaping () -> Bool)`

### `recordProactiveCardShown()`

### `recordProactiveCardActed()`

### `recordCompletedPTTTurn(repliedToCard: Bool)`

### `sampleForTesting(watching: Bool, listening: Bool, at date: Date)`

### `snapshotForTesting()`

### `assumeAuthorizedForTesting()`

### `uploadDirtyRecordsForTesting()`

### `retryAttemptsForTesting(_ dateKey: String)`

### `retryAfterForTesting(_ dateKey: String)`
