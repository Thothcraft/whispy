# `ring_custody_diagnostics.dart`

<small>`services/wals/ring_custody_diagnostics.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/ring_custody_diagnostics.dart)</small>

## enum `RingDiagnosticEvent`

Vocabulary, rather than arbitrary log text, keeps this buffer content-free.

## enum `RingDiagnosticReason`

## enum `RingCaptureRoute`

## class `_Trace`

## class `RingCustodyDiagnostics`

Small process-local flight recorder. Never used for custody or dedup.
Restart deliberately means "not observed", not a fabricated history.

### `_trace(String deviceId)`

### `timeout(String deviceId, RingDiagnosticReason reason)`

### `_prune(_Trace t)`
