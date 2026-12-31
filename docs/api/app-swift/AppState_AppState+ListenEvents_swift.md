# `AppState+ListenEvents.swift`

<small>`AppState/AppState+ListenEvents.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+ListenEvents.swift)</small>

## enum `ProactiveListenAdmission`

Whether a cloud-published proactive message earns a desktop delivery.

Pure so the decision is testable without a runtime owner, a notification
service, or a live listen socket — the handler previously had no way to
assert "shown here, suppressed there", only that it did not crash.

This deliberately stops at *routing*. Once a message is admitted it goes to
`NotificationService`, which owns the master toggle, the frequency throttle,
the snooze and the presence withholding. Re-deciding any of those here would
give the cloud a second, divergent copy of the user's notification policy,
which is the exact failure this type exists to prevent.

## enum `Reason : String, Equatable`

## enum `Outcome : Equatable`

## extension `AppState`

### `handleBackendSegments(_ segments: [TranscriptionService.BackendSegment])`

### `flushTranscriptPersistence()`

### `bindActiveSessionToBackendConversation(_ backendId: String)`

### `handleListenEvent(_ event: TranscriptionService.ListenEvent)`

Handle message events from Python backend `/v4/listen`

### `updateTranscriptDisplay()`

Update the display transcript — no-op since word count is tracked incrementally
and views use LiveTranscriptMonitor.segments directly

### `appendToTranscript(_ text: String)`

Append text to transcript (fallback when no word-level data)
