# `imu_forwarder.dart`

<small>`thoth/imu_forwarder.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/imu_forwarder.dart)</small>

## class `PendantImuForwarder`

thothcraft: windows the pendant's 6-axis IMU stream into
``imu.window.v1`` observations and posts them to room1
(``POST /api/v1/observations`` — rides the Brain relay when the node
is off-LAN). The node fuses these windows with the watch's own IMU
into per-subject + fused activity predictions.

The ``subject`` carries the wear mode — the pendant can be worn as a
necklace or strapped to the wrist like a watch — so room1 calibrates
each orientation independently.

### `attach(DeviceConnection connection)`

Subscribe the pendant's IMU notify + parsed-sample stream.
Idempotent — a fresh attach replaces any previous session.

### `detach()`

### `_onSample(List<double> s)`

### `_flush()`
