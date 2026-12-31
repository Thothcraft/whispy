# `wal_interfaces.dart`

<small>`services/wals/wal_interfaces.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_interfaces.dart)</small>

## class `IWalSyncProgressListener`

## class `IWalServiceListener extends IWalSyncListener`

## class `IWalSyncListener`

## class `IWalSync`

## class `IWalService`

## enum `WalServiceStatus`

## class `LocalWalSync implements IWalSync`

### `rehydrateForCurrentUser()`

Re-admits parked/retired WALs belonging to the currently signed-in account.

### `releaseStorageAdmission(int bytes)`

## class `SDCardWalSync implements IWalSync`

## class `StorageSync implements IWalSync`

## class `RingStorageSync implements IWalSync`

Ring-buffer storage sync (firmware 3.0.20+).
Mirrors StorageSync, with the ring as a single logical stream rather than a list of files.

## enum `FlashSyncStallReason`

Why the most recent flash-page drain pass stopped before reaching the
newest page enumerated from the device. A stall with the newest-page
pointer still advancing means the pendant is recording (an open recording
session starves the drain). A stall with zero free capture pages means the
pendant is full: it halts recording but stays armed in recording mode, and
serves no flash pages until the user presses the button to stop recording.

## class `FlashPageWalSync implements IWalSync`
