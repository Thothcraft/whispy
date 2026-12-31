# `wal_derived_sync_views.dart`

<small>`services/wals/wal_derived_sync_views.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_derived_sync_views.dart)</small>

## mixin `WalDerivedSyncViews on ChangeNotifier implements SyncProvider`

Derived sync views computed from a provider's raw [allWals], for SyncProvider
stand-ins (hermetic journeys, visual audits, perf scenarios, widget tests):
they exercise the same pending selection as the production provider.

### `dispose()`
