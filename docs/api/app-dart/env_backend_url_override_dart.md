# `backend_url_override.dart`

<small>`env/backend_url_override.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/env/backend_url_override.dart)</small>

## class `BackendUrlOverride`

### `isLoopbackUrl(String input)`

True when [input] parses to a loopback URL (127.x, localhost, ::1). On a
physical device loopback is the device itself — it only reaches a dev
machine through an `adb reverse` tunnel — so the settings UI warns.

### `_isPrivateHost(String host)`
