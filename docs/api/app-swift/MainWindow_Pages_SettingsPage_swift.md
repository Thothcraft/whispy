# `SettingsPage.swift`

<small>`MainWindow/Pages/SettingsPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/SettingsPage.swift)</small>

## struct `SettingsPage : View`

Settings page that wraps SettingsView with proper dark theme styling for the main window

## struct `SubscriptionPlanCatalogMerger`

## struct `SettingsContentView : View`

Dark-themed settings content matching the main window style

### `mergedSectionHeader(title: String, icon: String)`

Divider header used when two legacy sections are stacked on one merged
settings page (visually mirrors `advancedCategoryHeader` but lives here so
routing does not depend on the Sections content files).

## enum `SettingsSection : String, CaseIterable`

## enum `AdvancedSubsection : String, CaseIterable`
