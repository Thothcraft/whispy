# `background_resource_telemetry.dart`

<small>`utils/analytics/background_resource_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/background_resource_telemetry.dart)</small>

## class `BackgroundResourceSnapshot`

## class `BackgroundInterruptProcessLaunch`

Process-lifetime flag set after Home paints a frame. Statics die with the
isolate, so the first Home that completes a frame is a cold start and a
later Home is a same-process replacement. [peek] does not record a frame.

### `mark()`

Records that Home completed a frame in this process.

### `resetForTesting()`

## class `BackgroundResourceTelemetry`

Emits one privacy-safe summary when a real background session ends.

Audio, transcript content, device identifiers, and exact locations are
intentionally excluded. Analytics failures never affect lifecycle work.

### `_serialize(Future<void> Function() operation)`

### `_originProperties(Map<String, Object> checkpoint)`

### `_launchProperties(String? launchContext)`

### `_readBuild()`

### `_readGitSha()`

### `onPaused(BackgroundResourceSnapshot snapshot)`

### `unawaited(_serialize(()`

### `onResumed(BackgroundResourceSnapshotLoader loadSnapshot)`

## class `_BackgroundSessionStart`

## Functions

### `normalizeBackgroundInterruptLaunchContext(String? raw)`

Drops unrecognized launch labels so recovery never invents a reason.

### `_usableObservationIdentity(Object? raw)`

Real build/sha only. `unknown` and blanks are the super-property sentinels
for a missing PackageInfo or dart-define, not an originating build.
