# `watch_live_coverage.dart`

<small>`services/wals/watch_live_coverage.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/watch_live_coverage.dart)</small>

## class `WatchLiveCoverage`

Durable, owner-scoped proof that the phone already holds Watch audio.
Absence/corruption of proof can only keep a recovery copy, never discard it.

### `recordMany(List<(String, double, double, bool)> records)`
