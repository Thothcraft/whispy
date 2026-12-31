# `wal_syncs.dart`

<small>`services/wals/wal_syncs.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_syncs.dart)</small>

## class `WalSyncs implements IWalSync`

### `updateFirmwareVersion(String deviceId, String firmwareVersion)`

Re-route an already attached device after a device-info retry resolves it.

### `resolveDiscoveryFirmware(String? enriched, String? raw)`

Prefer the enriched firmware over the raw connect-object value, which is
frequently still 'Unknown'. A missing/'Unknown' enriched value falls back
to the raw one so behavior is never worse than before.

### `deleteWal(Wal wal)`

### `getMissingWals()`

### `getAllWals()`

### `getWalStats()`

### `_estimateWalSize(Wal wal)`

### `deleteAllSyncedWals()`

### `deleteAllPendingWals()`

### `start()`

### `stop()`

### `cancelSync()`

### `clearUserData()`
