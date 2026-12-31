# `wal_wav_worker.dart`

<small>`utils/audio/wal_wav_worker.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/audio/wal_wav_worker.dart)</small>

## class `WalWavWorkItem`

Send only data, never platform objects or the player/its capture state.

## class `RecordingWavJob`

## class `IsolateWavResult`

## Functions

### `decodeWalWorkItemInIsolate(WalWavWorkItem item)`

### `buildRecordingWavInIsolate(RecordingWavJob job)`

### `readLengthPrefixedFrames(Stream<List<int>> chunks)`

Incremental WAL framing: preserve complete frames before a truncated tail, while keeping
memory proportional to a frame/chunk rather than the duration of a recording.

### `_ensureOpusInitialized()`

### `_decodeToWav(WalWavWorkItem item, String outputPath)`
