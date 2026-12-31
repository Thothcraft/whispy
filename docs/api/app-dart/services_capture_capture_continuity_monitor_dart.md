# `capture_continuity_monitor.dart`

<small>`services/capture/capture_continuity_monitor.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_continuity_monitor.dart)</small>

## class `CaptureContinuityProbe`

## class `CaptureContinuityAlert`

## class `CaptureContinuityMonitor`

Invariant monitor: a connected pendant whose audio reaches neither the live
socket nor the local WAL.

Builds 1.0.560-563 (#20837) skipped the pendant capture start whenever a
reconnect landed during an upload pass. Firmware 3.0.21 discards audio while
a phone is connected but not subscribed, so nothing was recorded anywhere,
and the existing wedge monitor never saw it: `connected_no_bytes` watches
open capture sessions, and there was none. About 640 users hit the bug for
a week before anyone noticed.

This monitor declares `Capture Wedge Detected` with trigger
`connected_not_capturing` when, for longer than [threshold]:
- a pendant is connected and capture is expected to be on;
- capture holds no pendant audio subscription; and
- no pendant frame reached custody (WAL or socket, including audio the
transport delivered with no listener and capture persisted).

The event is emitted in every build: it is the promotion gate's direct
signal. Debug and TestFlight builds also raise [dogfoodAlert], which Home
shows as a banner, so a dogfooder sees the bug in minutes. It never retries
or restarts anything itself: recovery belongs to the controller.

### `observe(CaptureContinuityProbe probe)`

### `_resolve(DateTime now)`

### `_safeTrack(String event, Map<String, Object> properties)`
