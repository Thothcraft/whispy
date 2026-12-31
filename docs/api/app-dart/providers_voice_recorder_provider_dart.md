# `voice_recorder_provider.dart`

<small>`providers/voice_recorder_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/voice_recorder_provider.dart)</small>

## enum `VoiceRecorderState`

## class `VoiceRecorderProvider extends ChangeNotifier`

### `requestAutoSendOnNextTranscript()`

### `checkPendingRecording()`

Check for a WAV file persisted from a previous session.
Call this on app startup to recover interrupted recordings.

### `clearCallbacks()`

### `startRecording()`

### `_unwindFailedStart()`

Undo everything [startRecording] armed before handing the mic over — the
waveform timer, the open PCM sink and its file — and return to idle so the
chat bar drops back to the text field instead of wedging in `recording`.

### `stopRecording()`

### `processRecording()`

### `retry()`

### `_retryTranscription()`

### `_recordingsDirectory()`

### `_convertPcmFileToWavFile(File pcmFile, int sampleRate, int channels)`

Convert a PCM file on disk to a WAV file on disk.
Reads and writes in chunks to avoid loading the entire file into memory.

### `_cleanupPcmFile()`

### `_cleanupWavFile()`

### `splitWavFileIfNeeded(File wavFile, int sampleRate, int channels)`

### `_cleanupChunkFiles(List<File> chunks)`

Clean up chunk files after transcription (but not the original WAV).

### `_showTranscriptionFailedSnackbar(Object error)`

### `close()`

### `discardRecording()`

Discard the active draft without entering the transcription path. Await
sink closure before deleting files so a late disk write cannot recreate
a recording after the user has cancelled it.

### `dispose()`
