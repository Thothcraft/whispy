# `SearchAnalytics.swift`

<small>`Analytics/SearchAnalytics.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Analytics/SearchAnalytics.swift)</small>

## enum `SearchSurface : String, CaseIterable, Sendable`

Bounded search surfaces for desktop product analytics.

Raw query text, titles, paths, and prompts must never appear in PostHog
properties. These raw values are the only legal `search_surface` dimensions.

## enum `SearchAnalytics`
