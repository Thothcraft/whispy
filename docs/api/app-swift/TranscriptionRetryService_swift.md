# `TranscriptionRetryService.swift`

<small>`TranscriptionRetryService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/TranscriptionRetryService.swift)</small>

## class `TranscriptionRetryService : @unchecked Sendable`

Background service for retrying failed transcription uploads
Runs a periodic timer to check for pending/failed sessions and attempt upload

### `start()`

Start the retry service (call on app launch)

### `resumeAfterDatabaseRecovery()`

Resume the retry timer after database recovery (e.g. ViewModelContainer retry).

### `stop()`

Stop the retry service (call on app termination)

### `recoverPendingTranscriptions()`

Recover pending transcriptions on app launch
Call this after database initialization
