# `on_device_overflow_intake.dart`

<small>`services/on_device/on_device_overflow_intake.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/on_device/on_device_overflow_intake.dart)</small>

## Functions

### `intakeOnDeviceOverflow(LocalWalSyncImpl ledger)`

Overflow discovery belongs to on-device custody, including in its background
isolate. It no longer depends on Home's view or the retired owners writer.
