# `SilentMicDiagnostics.swift`

<small>`AppState/SilentMicDiagnostics.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/SilentMicDiagnostics.swift)</small>

## enum `CaptureLaunchContext`

## enum `Kind : String`

## struct `CapturePresence : Equatable`

Presence is sampled at the decision, not inferred from app activation. Nil
means macOS did not provide a trustworthy answer.

## enum `CaptureInputPresence`

Reads only HAL metadata; it does not start or configure an audio device.
A preferred input is resolved during capture on a serialized worker, so its
route is unknown here until a probe has actually selected it.

## enum `SilentMicDiagnosticTelemetry`

The exact, content-free PostHog contract for watchdog and armed lifecycle
events. Unknown HAL facts stay "unknown"; we never send device identifiers.

## struct `Snapshot`

## struct `SilentMicDiagnosticRateLimit`

At most six diagnostics per attempt and 24 per hour in this process.

## enum `SilentMicHALSnapshot`

## struct `Facts`
