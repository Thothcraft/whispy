# `debug_log_manager.dart`

<small>`utils/debug_log_manager.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/debug_log_manager.dart)</small>

## class `DebugLogManager`

Lightweight debug log manager to persist important diagnostics when
developer debug logging is enabled.

### `_dailyFileName()`

### `_ensureFile()`

### `getLogFile()`

### `setEnabled(bool enabled)`

### `_rotateIfNeeded(File f)`

### `_enqueueWrite(Future<void> Function() write)`

### `_append(String line)`

### `clear()`

### `listLogFiles()`

Returns available debug log files (within retention), sorted newest first.

### `logEvent(String type, Map<String, Object?> fields)`

Logs a structured diagnostic event (e.g., device/transcription connection changes)
