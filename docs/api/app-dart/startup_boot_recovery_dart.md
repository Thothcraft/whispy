# `boot_recovery.dart`

<small>`startup/boot_recovery.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/startup/boot_recovery.dart)</small>

## class `BootRecovery`

Persisted failure streak. A recovery boot does not clear it; only a full boot does.

### `recordSchemaUpgradeIfNeeded(BootJournal journal)`

The stamp is diagnostic; persisted-state loaders are tolerant on every boot.

### `failed(String stage)`

### `fullBootSucceeded()`

### `countInterruptedBoot(BootJournal journal)`

A process killed after any stage has no Dart catch. Count an unclosed boot once.
