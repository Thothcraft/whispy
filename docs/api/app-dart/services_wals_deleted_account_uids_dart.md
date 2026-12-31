# `deleted_account_uids.dart`

<small>`services/wals/deleted_account_uids.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/deleted_account_uids.dart)</small>

## Functions

### `readDeletedAccountUids()`

Read through the plugin's typed getter, which needs no `SharedPreferencesUtil.init` and
converts the list that comes back from disk untyped (`List<Object?>`) after a cold start.

### `withDeletedAccountUid(List<String> previous, String uid)`

Returns [previous] plus [uid] (deduplicated, newest last, bounded).
