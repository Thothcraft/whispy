# `firmware_update_check_session.dart`

<small>`utils/firmware_update_check_session.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/firmware_update_check_session.dart)</small>

## class `FirmwareUpdateCheckSession`

## class `FirmwareUpdateCheckSessionGuard`

Identifies the exact device connection that owns an asynchronous firmware
check. Reconnecting the same physical device still creates a new session.

### `start(String deviceId)`

### `invalidate()`

### `capture()`

### `isCurrent(FirmwareUpdateCheckSession session)`
