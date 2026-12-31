# `recording_wait_deferrals.dart`

<small>`services/wals/recording_wait_deferrals.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/recording_wait_deferrals.dart)</small>

## class `RecordingWaitDeferrals`

Paces repeat custody probes for one recording. The WAL ledger owns audio and
acknowledgment. This state only controls when the gate can send another POST.

### `isWaiting(String? key)`

### `defer(Set<String> keys, int? seconds)`

### `clear(Set<String> keys)`

### `_loadOwner()`

### `_save()`
