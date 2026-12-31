# `activity_seen.dart`

<small>`pages/activity/activity_seen.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/activity/activity_seen.dart)</small>

## class `ActivitySeen`

Whether Activity holds something worth a dot on Home's bell.

Only delight lights the bell: a new daily recap. Changes Omi made on its own
(memories, people, tasks) are listed in Activity but never light it, so the
bell does not turn into a chore. Activity is not a to-do list: opening or
leaving it marks everything seen, with no per-item read state.

The watermark belongs to the signed-in account: switching accounts neither carries one user's
seen time nor their lit dot into the next.

### `_write(int value)`

### `_syncOwner()`
