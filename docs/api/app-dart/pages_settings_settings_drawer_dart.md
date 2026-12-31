# `settings_drawer.dart`

<small>`pages/settings/settings_drawer.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/settings_drawer.dart)</small>

## class `SettingsDrawer extends StatefulWidget`

The Settings sheet: Account, then eight groups (Device, Recording & Transcription, Voice,
Notifications & Display, Integrations, Privacy & Data, Help & About, Developer Settings), plus
search over every row in Settings and its pages ([settingsSearchEntries]).

Every setting is at most one tap below the sheet: a group row opens its group page
(settings_groups.dart), whose rows open the same pages the sheet used to open directly.
Developer Settings keeps only developer tools.

### `show(BuildContext context)`

Opens Settings; resolves when the sheet closes (callers compare settings after that).

## class `_SettingsDrawerState extends State<SettingsDrawer>`

### `dispose()`

### `_open(SettingsDestination destination)`

### `_startSearch()`

### `_stopSearch()`

### `setState(()`

### `_planValue(UsageProvider usage)`

Show the subscriber's actual tier on the Plan & Usage row.

### `_showUpgradeRow(UsageProvider usage)`

Free readers who can still start a trial get Pocket's Upgrade row above Plan & Usage.

### `_buildSettings(BuildContext context)`

### `_buildSearchResults(BuildContext context)`

### `_buildHeader(BuildContext context)`

### `build(BuildContext context)`
