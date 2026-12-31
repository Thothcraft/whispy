# `omi_duration.dart`

<small>`ui/format/omi_duration.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/format/omi_duration.dart)</small>

## Functions

### `live(int seconds, AppLocalizations l10n)`

A live length retains seconds even after ten minutes or an hour.

### `offset(num seconds)`

A clock-style position: `m:ss` under an hour, `h:mm:ss` from an hour. Never drops the hours.

### `compact(int seconds, [AppLocalizations? l10n])`

A length in the fewest units that still read precisely: seconds under a minute, minutes and
seconds under ten minutes, whole minutes under an hour, hours and minutes under ten hours,
whole hours after that. Units are localized when [l10n] is given.

### `long(int seconds, [AppLocalizations? l10n])`

A length spelled out ("12 mins 34 secs", "2 hours 5 mins", "3 days 4 hours"), for screen
readers and running text. Falls back to English only when no [l10n] is available.
