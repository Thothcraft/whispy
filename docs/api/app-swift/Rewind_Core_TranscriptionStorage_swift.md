# `TranscriptionStorage.swift`

<small>`Rewind/Core/TranscriptionStorage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/TranscriptionStorage.swift)</small>

## actor `TranscriptionStorage`

Actor-based storage manager for transcription sessions and segments
Provides crash-safe persistence for transcription data during recording

### `invalidateCache()`

Invalidate cached DB queue (called on user switch / sign-out)

### `ensureInitialized()`

Ensure database is initialized before use

### `interruptedMeetingEnd(before launch: Date, now: Date)`

The latest local session from a previous process, with a trustworthy capture end.
Run before opening this launch's first session; recovery may already have finalized it.

### `bindBackendConversation(id: Int64, backendId: String)`

Bind a local recording session to the backend conversation id announced by `/v4/listen`.
This is not completion: the backend conversation may still be `in_progress` until stop/finalize.

### `markSessionPendingUpload(id: Int64)`

Mark session as pending upload

### `markSessionUploading(id: Int64)`

### `markSessionFailed(id: Int64, error: String)`

Mark session as failed with error.
No-op if the session is already completed (prevents race with concurrent completion).

### `incrementRetryCount(id: Int64)`

Increment retry count for a session.
No-op if the session is already completed (prevents race with concurrent completion).

### `deleteSession(id: Int64, expectedGeneration: Int? = nil)`

Delete a session and its segments

### `updateStarredByBackendId(_ backendId: String, starred: Bool)`

Update starred status by backend conversation ID

### `updateTitleByBackendId(_ backendId: String, title: String)`

Update title by backend conversation ID

### `updateFolderByBackendId(_ backendId: String, folderId: String?)`

Update folder by backend conversation ID

### `deleteSegmentsByBackendIds(sessionId: Int64, segmentIds: [String])`

Delete segments by their backend segment IDs

### `getSegments(sessionId: Int64)`

Get all segments for a session ordered by segmentOrder

### `getSegmentCount(sessionId: Int64)`

Get segment count for a session

### `getSession(id: Int64)`

Get a session by ID

### `getActiveSession()`

Get the currently active recording session (if any)

### `getPendingUploadSessions()`

Get sessions pending upload

### `getFailedSessions(maxRetries: Int = 5)`

Get failed sessions that can be retried

### `getSessionsNeedingFinalization(maxRetries: Int = 5, uploadingStaleAfter seconds: TimeInterval = 300)`

Get all unfinished sessions that should be finalized or retried by the canonical finalizer.
Failed local-segment sessions never exhaust (see `FinalizationRetryPolicy`), including rows an
older build stranded at `retryCount >= maxRetries`.

### `getCrashedSessions()`

Get sessions that were left in "recording" status (crashed)

### `getStuckUploadingSessions(olderThan seconds: TimeInterval)`

Get sessions stuck in 'uploading' status for longer than the given threshold (in seconds)
These are sessions where the app quit/crashed during upload or markSessionCompleted failed silently

### `getSessionWithSegments(id: Int64)`

Get a session with its segments

### `getSessionsNeedingRecovery()`

Get all sessions needing recovery (crashed, pending, or failed with retries left)

### `getStats() async throws -> (totalSessions: Int, pendingCount: Int, failedCount: Int, completedCount: Int)`

Get storage statistics

### `getSessionByBackendId(_ backendId: String)`

Get a session by backend ID

### `getSyncedSessions(limit: Int = 100, offset: Int = 0)`

Get all sessions synced from backend (for display in Conversations page)

### `getSiriEligibleSessions(limit: Int, since: Date)`

Newest completed, in-scope backend conversations for the bounded Siri snapshot.

### `updateStarred(id: Int64, starred: Bool)`

Update starred status for a session

### `getStarredSessions()`

Get starred sessions

### `getCachedConversation(id: String)`

Read the richest cached projection for a detail screen.

### `getLocalOmiCaptureConversationsCount()`

Count companion to getLocalOmiCaptureConversations. Keeping the same
predicate prevents the archive from reporting a mixed-source cache total.
