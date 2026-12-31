# `preferences_quarantine.dart`

<small>`backend/preferences_quarantine.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/preferences_quarantine.dart)</small>

## Functions

### `restoreThenPrune(SharedPreferences prefs)`

Puts back string lists that were archived only because they came back from disk untyped
(`List<Object?>`), then prunes. Runs the restore once per install: a list whose newest archive
is a JSON array of strings and whose key is now absent is the state that bug left behind.
Lists holding anything else were genuinely corrupt and stay archived.

### `static(String, int?) _parse(String archive)`
