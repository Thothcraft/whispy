# `conversation_location_capture.dart`

<small>`services/capture/conversation_location_capture.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/conversation_location_capture.dart)</small>

## class `ConversationLocationCapture`

Captures the location that belongs to a recording before the backend can
finalize its conversation.

Foreground recording only needs while-in-use / ACCESS_FINE_LOCATION (or
coarse). Android does **not** need ACCESS_BACKGROUND_LOCATION for this
path: capture runs on the UI isolate while the activity is visible, and
the optional periodic refresh runs inside FOREGROUND_SERVICE_LOCATION.

### `_defaultCurrentPosition()`

Medium accuracy maps to Android PRIORITY_BALANCED_POWER_ACCURACY so a
while-in-use / approximate grant can still return a fix.

### `_defaultLastKnownPosition()`

### `_isFresh(Position position)`

### `uploadCompatibilitySnapshot(Geolocation geolocation)`

Best-effort compatibility write for the backend user-location cache.

### `_enqueueUpload(Geolocation geolocation)`

### `_capturePosition()`
