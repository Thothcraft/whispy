# `on_device_segment_snapshot.dart`

<small>`services/on_device/on_device_segment_snapshot.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/on_device/on_device_segment_snapshot.dart)</small>

## class `OnDeviceSegmentSnapshot`

The durable request input for an immutable continuation session. A retry
must not run a speech model again and change an already accepted chunk.
