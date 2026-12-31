# `settings_search_index.dart`

<small>`pages/settings/settings_search_index.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/settings_search_index.dart)</small>

## enum `SettingsDestination`

Where a Settings row (or a search result for it) takes the reader.

`openSettingsDestination` (settings_destinations.dart) routes every value; its switch is
exhaustive, so adding a destination without a route does not compile.

## class `SettingsSearchScope`

Which conditional rows are on screen right now. A search result only exists while its row does.

## class `SettingsSearchEntry`

One searchable Settings row.

Rule (chat-apps-settings #3): every entry is a row that really exists. [rowFile] is the source
file that renders the row, and it renders the title with `l10n.<key>`; [destination] opens the
page that holds (or is) that row. `test/unit/settings_search_index_test.dart` checks both, so an
entry cannot outlive its row.

## Functions

### `searchSettings(AppLocalizations l10n, String query, SettingsSearchScope scope)`

The entries whose rows are on screen for [scope] and whose title contains [query]
(case-insensitive). An empty query matches nothing.
