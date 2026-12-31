# `wal_orphan_recovery.dart`

<small>`services/wals/wal_orphan_recovery.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_orphan_recovery.dart)</small>

## extension `LocalOrphanRecovery on LocalWalSyncImpl`

### `_maybeRecoverOrphanAudio()`

### `recoverOrphanAudio() => _orphanRecoveryInFlight ??= ()`

Explicit recovery pass, separate from startup admission/native intake.
Coalesced across resume/timer wakes. No audio mutation and no second uploader.
Registered as lag work: the census walks every file in Documents (~168k on a heavy phone) and
copies that inventory into its isolates from the UI isolate, so a stall it causes is named.

### `_recoverOrphanAudioOnce().whenComplete(()`

### `fence()`

### `_enqueueBuffer(()`

### `rollbackUnpublished()`

### `_orphanUploadNeedsHold(SharedPreferences prefs)`

### `_emitOrphanRecovery(RecordingOrphanCensus? census, Map<String, int> skips, String result)`

## Functions

### `_orphanCloudConfigKnown(Object? value)`
