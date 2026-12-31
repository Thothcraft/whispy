# `AnalyticsManager+FirstRealAppCard.swift`

<small>`ProactiveAssistants/FirstRealApp/AnalyticsManager+FirstRealAppCard.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/FirstRealApp/AnalyticsManager+FirstRealAppCard.swift)</small>

## enum `FirstRealAppCardTelemetry`

Telemetry surface for the one-time first-real-app tap-to-ask card.

The funnel this feature is judged on is one event with a phase: how many
installs saw the card, how many acted on it, and by which route. Splitting
that across several event names would make the conversion a join.

Bounded dimensions only. The card's copy names the frontmost application,
and that name — like every notification title and window title — never
leaves the machine. There is no allow-listed application-category dimension
on this event, so none is sent; the phase alone answers the product
question.

## enum `Phase : String, Equatable, CaseIterable`

Where one card's life ended (or began). Closed set: `shown` is emitted at
delivery, and at most one terminal phase follows it.

## extension `AnalyticsManager`

### `firstRealAppCard(phase: FirstRealAppCardTelemetry.Phase)`

One event, one bounded phase. See `FirstRealAppCardTelemetry`.
