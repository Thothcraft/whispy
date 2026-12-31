# `lag_recorder.dart`

<small>`utils/analytics/lag_recorder.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/lag_recorder.dart)</small>

## enum `LagInteraction`

Where the user was and what they were doing when a frame was produced.

## class `LagRecorder`

Local lag recorder for real devices (release and TestFlight builds).

Host `flutter test` cannot raster and cannot reproduce production iOS
conditions, so this records what the device actually did: every frame's
UI-thread (build) and raster-thread time, which surface it belonged to,
whether the user was scrolling or had just tapped, tap-to-frame latency, and
UI-isolate stalls between frames. It writes to the local debug log only,
behind Settings → Developer → Debug logs; nothing is sent anywhere.

Thresholds are fixed so captures compare across devices: a frame is slow
when either thread took over 16.7 ms, severe over 33.3 ms, a freeze over
100 ms. Per frame it costs a few integer comparisons; only severe frames,
slow taps and stalls allocate.

### `active(bool value)`

### `setSurface(String surface)`

The page or tab the next frames belong to.

### `_scrollStart()`

### `_scrollEnd()`

### `onPointerDown(int pointer, Offset position)`

### `onPointerMove(int pointer, Offset position)`

### `onPointerCancel(int pointer)`

### `onPointerUp(int pointer)`

A pointer lifted without travelling: a tap. Times it to the end of the
next frame's UI work, which includes the tap handler's own synchronous
work: the global pointer route runs before the gesture arena sweeps, and
the sweep is what fires `onTap`.

### `recordTap(String surfaceAtTap, int us)`

### `observeTimings(List<FrameTiming> timings)`

### `startWatchdog()`

Starts the stall watchdog: a timer that notices when the UI isolate was
blocked (JSON decode, sorting, sync I/O) even between frames.

### `stopWatchdog()`

### `_tick()`

### `recordStall(int lateUs)`

### `writeReport(String reason)`

The capture: worst frames, stalls and taps since the last report, plus
per-surface summaries. Written when the app goes to the background and
every few minutes in the foreground.

### `_stats(String surface)`

### `_surfaceAt(int us)`

### `_interactionAt(int us)`

### `_frameLogAllowed()`

### `_keepWorst(List<Map<String, Object?>> list, Map<String, Object?> record, String key, [int? scoreUs])`

### `_emit(String type, Map<String, Object?> fields)`

## class `_SurfaceStats`

## class `_SurfaceMark`

## class `_Span`
