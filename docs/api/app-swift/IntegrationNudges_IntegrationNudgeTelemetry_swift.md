# `IntegrationNudgeTelemetry.swift`

<small>`IntegrationNudges/IntegrationNudgeTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/IntegrationNudges/IntegrationNudgeTelemetry.swift)</small>

## enum `IntegrationNudgeTelemetry`

Closed, privacy-safe telemetry contract for proactive integration nudges.

The funnel this measures is: a nudge was delivered → the user acted on it.

There is deliberately no "suppressed" event. Every reason a recognized window
does not produce a card is a deterministic function of the budgets in
``IntegrationNudgePolicy`` and the Shown events already recorded, and the
states that dominate — already connected, opted out, cooling down — hold for
days while apps like Finder are activated dozens of times an hour. An event
for them is unbounded volume that tells the analysis nothing it cannot
derive. It deliberately does **not** re-measure
the connect itself; once the user taps Connect, the existing
``IntegrationConnectTelemetry`` funnel takes over from
`ConnectorImportRunner`, tagged with the ``IntegrationConnectTelemetry/Surface/nudge``
surface so nudge-sourced connects are attributable without a parallel schema.

`connector_id` is the *bare* connector id (`email`, `notion`) so these events
join to `IntegrationConnectTelemetry` on the same property with the same
shape; `route` (`import` / `export`) is what disambiguates ChatGPT and Claude,
which exist on both sides of the catalog.

Payloads carry bounded dimensions only. The triggering app is reported as its
**catalog trigger id** — a value from a closed set this repo defines — never
the raw `NSRunningApplication.localizedName`, bundle identifier, window
title, or URL. Window titles in particular are content: "Re: layoffs — Gmail"
must never leave the machine, so title matching happens locally and only the
matched trigger id is emitted.

## enum `Action : String, CaseIterable`

What the user did with a delivered nudge. Closed set.

## enum `TriggerKind : String, CaseIterable`

How the trigger was recognized. Distinguishes a native app activation from
a browser window whose title matched a site, because their false-positive
rates are different and should be separable in analysis.
