# `native_recording_intake.dart`

<small>`services/wals/native_recording_intake.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/native_recording_intake.dart)</small>

## class `NativeRecordingIntake`

The only native-file discovery and migration path. Serialized scans prevent
finalize/resume/receipt races, while the ledger persists file-name identity.

### `scan()`

### `_scan(int generation, String uid)`

## Functions

### `nativeRecordingDirectory()`

### `countBatchRecordingFrames(String path)`

Counts complete length-prefixed frames (`[4-byte LE length][payload]`) in a
batch `.bin` file. Reads in fixed 64 KB chunks so a long recording is never
loaded whole into memory, and only counts a frame once its full payload is
present — a truncated tail frame (e.g. from a crash-recovered file) is not
counted, keeping the duration exact.
