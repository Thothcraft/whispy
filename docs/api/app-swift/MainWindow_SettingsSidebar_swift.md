# `SettingsSidebar.swift`

<small>`MainWindow/SettingsSidebar.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/SettingsSidebar.swift)</small>

## struct `SettingsSearchItem : Identifiable`

## enum `SettingsSidebarMetrics`

## enum `SettingsSidebarRoutes`

**The rows this list actually shows**, as a value rather than a literal inside a `body`.

`ShellDestination.unreachable()` reads it: `Permissions` is an established page whose only way in
is a row here, so "the row exists" has to be something a test can hold. Delete it and the
reachability check names the page that lost its door instead of leaving it to be discovered in
the app (INV-NAV-1).

## struct `SettingsSidebar : View`

Settings sidebar that replaces the main sidebar when in settings

## struct `SettingsSidebarItem : View`

## struct `SettingsSubsectionItem : View`

## struct `SettingsSearchResultRow : View`

## struct `SettingHighlightModifier : ViewModifier`

### `body(content: Content)`
