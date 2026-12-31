# `AnalyticsManager+DailySummary.swift`

<small>`MainWindow/Dashboard/AnalyticsManager+DailySummary.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/AnalyticsManager+DailySummary.swift)</small>

## enum `DailySummaryTelemetryPhase : String`

Telemetry for the daily summary card in Chat.

Phases only. The summary's headline, overview, highlights, and action items are the user's own
day; none of it goes to PostHog (desktop `AGENTS.md` → product analytics integrity). What we
need to know is whether the card is seen, opened, acted on, and cleared — six bounded values
answer that.

## extension `AnalyticsManager`

### `trackDailySummary(_ phase: DailySummaryTelemetryPhase)`

## extension `AnalyticsManager`

### `trackMemoryReviewCardShown(source: MemoryReviewSource, itemCount: Int)`

The card rendered with rows in it. Emitted once per mount, not once per re-render.
