# `on_device_usage.dart`

<small>`services/on_device/on_device_usage.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/on_device/on_device_usage.dart)</small>

## enum `OnDeviceUsageRoute`

## class `OnDeviceUsageTracker`

Counts completed on-device transcription, never transcript text or record ids.
Live sockets aggregate their chunks into one event; a finished offline WAL is
one event. Analytics failures must not affect capture or local custody.

### `flush()`
