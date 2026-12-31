# `wal_derived_views.dart`

<small>`services/wals/wal_derived_views.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_derived_views.dart)</small>

## class `WalDerivedViews`

Mutable rows report dirty identities, so a status/progress refresh updates
contributions in O(changed), without reading the synced history. Membership
changes install a new inventory revision. Lists materialize lazily and are
shared by all selectors; pending selection visits only forward-moving work.

### `sync(Iterable<Wal> wals)`

Adopts a new inventory snapshot without rebuilding unchanged rows.

A capture flush adds one row to an index that can hold ~100k synced
recordings; constructing fresh views for it cost seconds of UI-isolate
time per flush. This pass does only identity lookups for retained rows
and the full per-row work for added or removed ones. Every selector
afterwards equals a fresh `WalDerivedViews(wals)` over the same list.

### `_syncAll(List<Wal> wals)`

### `_remove(Wal w)`

### `_indexId(String id, Wal w)`

### `_unindexId(String id, Wal w)`

### `rowsForIds(Set<String> ids)`

### `refresh()`

### `dispose()`

### `_apply(Wal w)`

### `_invalidatePendingWork()`

### `_newestFirst(Wal a, Wal b)`

### `_dayTotals(int nowSeconds)`

## class `_ViewBucket`

## class `_ViewEntry`

## Functions

### `pendingSyncRows(Iterable<Wal> wals)`

Shared pure selection used by provider views and standalone fixtures. Synced
phone twins suppress device rows even though they are absent from pending.

### `_visibleSyncRows(List<Wal> pending, bool Function(String) hidden)`
