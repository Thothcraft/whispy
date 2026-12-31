# `StorefrontPlansView.swift`

<small>`MainWindow/Pages/Settings/Storefront/StorefrontPlansView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Storefront/StorefrontPlansView.swift)</small>

## struct `StorefrontPlansView : View`

Pure presentation of the ladder-v1 plans payload. Every plan name, price, line and
button label is the backend's string; the only client words are sheet chrome (badges,
the Monthly chip, expand, manage, empty and error) — the same set mobile keeps in l10n.

## struct `StorefrontUsageMeter : View`

The backend's meter line over a bar; nothing renders without a line.

## struct `StorefrontBudgetBanner : View`

80% nudge and exhausted-budget entry. At 100% the payload has no nudge line, so the
banner uses the backend's exhausted-surface header.
