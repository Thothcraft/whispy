# `local_recordings_provider.dart`

<small>`providers/local_recordings_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/local_recordings_provider.dart)</small>

## enum `LocalUploadOutcome`

## class `LocalRecordingsProvider extends ChangeNotifier`

Home's view of explicit Transcribe Later custody. No queue, scanner or uploader.

### `setConversationProvider(ConversationProvider provider)`

### `_onConversationsCompleted()`

### `_surface(SyncLocalFilesResponse result)`

### `_onLedgerChanged()`

### `refresh()`

### `_refresh()`

### `_readLedger()`

### `getById(String id)`

### `upload(LocalRecording rec)`

### `isPlaying(LocalRecording r)`

### `canPlay(LocalRecording r)`

### `togglePlayback(LocalRecording r)`

### `share(LocalRecording r)`

### `getWaveform(LocalRecording r)`

### `_generateWaveform(Map<String, dynamic> params)`

### `clearUserData()`

### `_onAudioChanged()`

### `dispose()`
