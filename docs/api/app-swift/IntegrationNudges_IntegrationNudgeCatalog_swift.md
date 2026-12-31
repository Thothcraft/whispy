# `IntegrationNudgeCatalog.swift`

<small>`IntegrationNudges/IntegrationNudgeCatalog.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/IntegrationNudges/IntegrationNudgeCatalog.swift)</small>

## enum `IntegrationNudgeRoute : Equatable, Hashable`

Where a nudge sends the user when they accept it.

Both cases already exist as automation presentation targets, so accepting a
nudge opens exactly the sheet the Apps tab would — there is no second,
nudge-only connect path that could drift from the real one.

## enum `IntegrationNudgeTriggerMatch : Equatable`

How an integration is recognized from the frontmost window.

## struct `IntegrationNudgeTrigger : Equatable`

## struct `IntegrationNudgeCatalogEntry : Equatable`

One integration, its pitch, and what recognizes it.

This is the single source of truth for integration value propositions. The
proactive nudge and the connector sheet's "What you get" section read the
same `pitch`/`useCases`/`dataScope`, so a user who is nudged and a user who
browses the Apps tab are told the same thing.

## enum `IntegrationNudgeCatalog`
