# `capture_liveness_watchdog.dart`

<small>`services/capture/capture_liveness_watchdog.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_liveness_watchdog.dart)</small>

## class `CaptureLivenessWatchdog`

Independent of socket keepalive: readiness is not evidence of fresh audio.
Observations are scoped to a committed live session, and recoveries keep its
recording identity. This never controls a pendant subscription or uplink.

### `reset()`
