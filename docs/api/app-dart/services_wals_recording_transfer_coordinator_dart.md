# `recording_transfer_coordinator.dart`

<small>`services/wals/recording_transfer_coordinator.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/recording_transfer_coordinator.dart)</small>

## enum `WakeTrigger`

The event that made another recording-transfer pass worthwhile.

All recording recovery paths use this closed set so a wake can be audited
without introducing a second recovery owner.

## class `RecordingTransferDrainResult`

Result reported by the production drain seam.

A local WAL upload can fail per batch and still return normally from
`syncAll`. [failed] makes that durable retry signal explicit without
changing WAL state transitions: failed WALs remain retryable (`miss`).

## class `RecordingTransferCoordinator`

The single owner for recording recovery.

Foreground, device reconnect, watchdog and periodic wakes discover and drain
backlog. Background wakes run at most two serial passes plus bounded retries;
only the OS periodic window fences live capture, and every pass has a hard
time limit. A running pass keeps its Android transfer
keep-alive until completion or cancellation so screen-off cannot kill
BLE/cloud file sync (#5221). It knows no provider or transport details.

### `_noop()`

### `noteDeviceProgress()`

Called for nonempty ring DATA at admission, before disk work can queue.
Control notifications and elapsed wall time cannot keep a read alive.

### `cancelPeriodicWake()`

Retire an expired OS window before any further discovery/upload stage.
Returns true only while that window's own drain is running, the one
transfer the window may cancel. A pass another wake started, or a device
transfer the user started, keeps running after the window ends.

### `_listenToConnectivity(Stream<bool>? connectivityChanges, bool initiallyConnected, Stream<void>? networkChanges)`

### `_armWatchdog()`

### `watchdogTick()`

### `setForeground(bool isForeground)`

Records the foreground state. Retries and the cooldown-end wake keep
running in the background while the process is alive (bounded by
[_maxBackgroundRetries]); a coalesced extra pass stays foreground-only (#5221).

### `wake(WakeTrigger trigger)`

Coalesces concurrent events into a single extra serial pass. Five wakes
during one pass therefore run at most two passes and never parallel drains,
including while backgrounded.

### `_preferWake(WakeTrigger? existing, WakeTrigger incoming)`

### `_wakePriority(WakeTrigger trigger) => switch (trigger)`

### `_run(WakeTrigger firstWake)`

### `_runPass(WakeTrigger trigger)`

### `arm()`

### `check()`

### `_holdAbandonedPass(Future<void> abandoned)`

### `_runPassBody(WakeTrigger trigger, int generation)`

### `_tryReconcile()`

Runs a reconcile pass, reporting failure instead of propagating it.

### `_scheduleRetry(String reason)`

### `fire()`

### `dispose()`
