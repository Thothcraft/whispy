# `capture_composition.dart`

<small>`services/capture/capture_composition.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_composition.dart)</small>

## class `CaptureDependencies`

Aggregate of existing CaptureSeams types plus missing I/O boundaries.
All fields required; supplying some fakes can never select production defaults.

## Functions

### `composeCaptureWedgeMonitor()`

### `composeCaptureContinuityMonitor()`

Wires [CaptureContinuityMonitor] to the same analytics sink as the wedge
monitor. Its banner shows only in debug and TestFlight builds.

### `_installMobileStandardBatch(CaptureProvider provider)`
