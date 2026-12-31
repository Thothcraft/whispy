# `watch_calibration.dart`

<small>`thoth/watch_calibration.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/watch_calibration.dart)</small>

## class `ImuWindow`

One 1s IMU window (x/y/z accel in g).

### `features()`

Gravity direction, motion along the three principal axes, and
sample-to-sample motion. PCA is fitted to the centered XYZ window.

### `_principalVariances(double xx, double yy, double zz, double xy, double xz, double yz)`

## enum `ImuDecision`

## class `ImuDetectionSettings`

### `field(String key, double fallback, double min, double max)`

### `evaluate(List<WatchPrediction> matches)`

## class `ImuDiagnostics`

## class `_CaptureProfile`

### `_CaptureProfile(List<ImuWindow> windows)`

### `distance(List<double> features, double orientationWeight)`

## class `WatchPrediction`

## class `WatchCalibration`

Labeled capture + live predictor over the watch's IMU stream.

### `updateDetectionSettings(ImuDetectionSettings settings)`

### `_resetDecisionHistory()`

### `startListening()`

Subscribe the watch's sample stream (idempotent). Called when the
page mounts the card — safe while disconnected (stream stays open).

### `stopListening()`

### `_onSample(Map<String, double> s)`

### `_clearWindow()`

### `_closeWindow(double durationSeconds)`

### `deleteLabel(String label)`

### `_file()`

### `persist()`

### `_load()`

### `_rank(List<double> features)`

### `predict(ImuWindow window)`
