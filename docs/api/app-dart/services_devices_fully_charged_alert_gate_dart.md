# `fully_charged_alert_gate.dart`

<small>`services/devices/fully_charged_alert_gate.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/fully_charged_alert_gate.dart)</small>

## class `FullyChargedAlertGate`

Decides when the "Omi is fully charged" notification may fire.

The phone only learns the pendant level when a BLE battery sample arrives.
A cached 100% from an earlier charge must not notify on the next plug-in:
the sample has to be timestamped strictly after the charge-start edge, and
the device has to have stayed on the charger for [minimumOnChargerDwell].

State is per device id. A link drop keeps that device's once-per-cycle
alert; it does not suppress a different pendant, and it does not survive
evidence of a new charge cycle (an observed unplug, or a reconnect whose
first fresh sample is below 100). The map keeps at most [maxTrackedDevices]
identities. Disconnect marks a device evictable; a newly seen identity past
the bound drops the oldest disconnected one.

Dwell is measured with a monotonic clock ([Stopwatch] unless a test injects
one). [Stopwatch] excludes deep suspend on Android. The edge-to-notify
window is one minute and the phone is in use while docking, so time spent
suspended in that window is acceptable. Sample freshness stays on wall
timestamps against the charge-edge wall time — the phone stamps both, and
a backward step of the wall clock must not promote a cached reading.

Sixty seconds is the dwell. Charger inrush makes the fuel gauge spike for
a short stretch after dock (David, 2026-10-11: the notification fired at
the plug-in instant while the device face showed 66%, 15 minutes to 80%).
A few seconds still races that spike. Several minutes would leave a
genuinely full pendant sitting on the charger after the notification
itself says to unplug. One minute lets the first post-dock sample settle
and still tells the user to unplug about a minute after a confirming 100%.

### `dispose()`

### `reset()`

Drops every device cycle. Account switch must not keep another user's alert.

### `onChargeStarted(String deviceId)`

Plug-in, or a reconnect while the device is still on the charger.
Restarts the dwell anchor. Does not clear [hasAlertedFor] by itself: one
notification per charge cycle, and a link drop is not an unplug. A later
fresh sample below 100 after this restart is evidence the cycle ended
while the link was down.

### `onUnplugged(String deviceId)`

Charger removed. Clears the dwell and the once-per-cycle alert.

### `onLinkLost(String deviceId)`

BLE dropped. Cancels a pending dwell fire so the old window cannot
notify while the link is down. The charge cycle survives until an
unplug observation or a reconnect with a fresh sub-100 sample. The
device stays in the map until a newer identity needs the slot.

### `markPresented(String deviceId)`

The notification passed the permission check and [createNotification] ran.
Mismatch telemetry waits for this; an attempt that never presented must
not look like a delivered alert that the fuel gauge then corrected.

### `_noteNewCycleEvidence(_Cycle cycle, int level, DateTime sampleAt)`

### `_maybeRecordMismatch(_Cycle cycle, int level, DateTime sampleAt)`

### `_isFreshSample(_Cycle cycle, DateTime sampleAt)`

### `_evaluate(String deviceId, _Cycle cycle)`

### `_fire(String deviceId, _Cycle cycle, int level)`

### `_retain(String deviceId)`

### `_evictionCandidate()`

### `_touch(String deviceId)`

### `_drop(String deviceId)`

## class `_Cycle`

### `cancelTimer()`
