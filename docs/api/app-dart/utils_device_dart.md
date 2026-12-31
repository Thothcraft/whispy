# `device.dart`

<small>`utils/device.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/device.dart)</small>

## enum `FirmwareUpdateCheck`

Outcome of a firmware lookup that got an answer, as far as the firmware update page may claim it.

[releaseUnavailable]: the answer has no usable release (empty, draft, or a version that does not parse),
so it is as inconclusive as no answer. [firmwareTooOld] and [appUpdateRequired] distinguish a usable
release's device and app requirements so the page can explain the actual blocker. [currentVersionUnknown] is a device-side
failure: the paired device reported no revision or one that does not parse (e.g. the `Unknown` sentinel
after a failed BLE read), so no lookup can be conclusive.

## class `DeviceUtils`

### `analyticsHardwareFamily(BtDevice device)`

Closed, analysis-safe hardware family used by product telemetry.

### `_tryParseVersion(Object? value)`

### `matches(String? value)`

### `isVariant(String value)`

### `getDeviceImageFromBtDevice(BtDevice device)`

Convenience method when you have a BtDevice object
