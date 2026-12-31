# `device_mute_sync.dart`

<small>`services/capture/device_mute_sync.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/device_mute_sync.dart)</small>

## class `DeviceMuteSync`

Pause/mute contract for the CV1 pendant (issue #5054).

The pendant is the source of truth. BLE disconnect must not resume capture.
Only an explicit unmute resumes it.
