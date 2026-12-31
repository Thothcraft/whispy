# `StorefrontPlansSection.swift`

<small>`MainWindow/Pages/Settings/Storefront/StorefrontPlansSection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Storefront/StorefrontPlansSection.swift)</small>

## struct `StorefrontPlansSection : View`

Loads the plans payload for one surface and renders it. Purchases go back to the
settings host, which owns the existing checkout-session / upgrade-subscription rails.

## struct `StorefrontBudgetEntry : View`

Budget nudge (80%) and exhausted entry (100%). Dark unless both desktop flags are on and
the backend reports a ladder usage budget. The sheet opens with `trigger=usage_budget`,
the backend's exhausted surface (Pro sees Architect there and nowhere else).

## struct `StorefrontFeatureEntry : View`

Context entry only where a feature already exists. Server gate/cap + both flags are required.
