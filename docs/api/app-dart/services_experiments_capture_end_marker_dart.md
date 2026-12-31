# `capture_end_marker.dart`

<small>`services/experiments/capture_end_marker.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/experiments/capture_end_marker.dart)</small>

## class `CaptureEndMarkerPolicy`

Kill switch for the end-of-recording marker. On unless the flag resolves
true: the marker deletes nothing and changes no custody, so an unknown or
unreadable flag keeps it on.
