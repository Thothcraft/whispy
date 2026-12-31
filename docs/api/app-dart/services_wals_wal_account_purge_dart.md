# `wal_account_purge.dart`

<small>`services/wals/wal_account_purge.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_account_purge.dart)</small>

## extension `_WalAccountPurge on LocalWalSyncImpl`

Recordings of accounts deleted from this phone, and the file-ownership checks
every deletion of a recording goes through.

### `_fileReferencedByOtherWal(Wal wal, String fileName)`

### `_purgeDeletedAccountWalsAtLoad(int generation)`

Foreign-owner records left by accounts deleted from this phone are removed at
load instead of parked forever: the user asked for that data to go, and a parked
backlog of a dead account would otherwise be rewritten into the index on every
save for the life of the install. Returns false when the session moved on.

### `_purgeAccountWals(String uid)`

Purges active, retired and foreign recordings owned by [uid].
Unstamped index rows count as the signed-in account's. Unindexed files
need an exact receipt.

### `_purgeUnindexedAccountWals(Set<String> owners, int generation)`

### `_reconcileCurrentOwnerSync()`

Synchronously reconciles active (`_wals`), foreign (`_foreignWals`), and
retired (`_retiredWals`) buckets when a signed-in user is present.

### `_reconcileAndPersistCurrentOwner()`

### `_rehydrateForCurrentUser()`
