# `device_capture_clock.dart`

<small>`services/wals/device_capture_clock.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/device_capture_clock.dart)</small>

## Functions

### `deviceClockCollisionPrefix(String prefix, int nonce)`

The backend reads clke only directly before the trailing timestamp. A
collision nonce belongs before that token, never between it and the time.
