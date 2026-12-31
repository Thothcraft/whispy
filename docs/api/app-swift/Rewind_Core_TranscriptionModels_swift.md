# `TranscriptionModels.swift`

<small>`Rewind/Core/TranscriptionModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/TranscriptionModels.swift)</small>

## enum `TranscriptionSessionStatus : String, Codable, CaseIterable`

Status of a transcription session (upload/sync status)

## enum `TranscriptionFinalizationStrategy : String, Codable, CaseIterable`

## enum `TranscriptionConversationRole : String, Codable, CaseIterable`

The logical kind of conversation captured by one local recording session.
This is persisted at session creation so later retries do not have to infer
meeting provenance from whichever finalization event happened to win.

## enum `TranscriptionFinalizationReason : String, Codable, CaseIterable`

## enum `LocalConversationStatus : String, Codable, CaseIterable`

Conversation processing status (from backend)
Matches ConversationStatus in APIClient.swift

## enum `ConversationCacheCompleteness : String, Codable, CaseIterable`

## struct `TranscriptionSessionRecord : Codable, FetchableRecord, PersistableRecord, Identifiable`

Database record for transcription recording sessions
Stores metadata about a transcription session for crash recovery and retry
Also serves as local cache for conversations synced from backend

### `canAcceptCompletion(backendId incomingBackendId: String)`

Whether a completion event can attach this backend conversation ID.

### `isReadyForRetry(now: Date = Date())`

Check if enough time has passed since last update for retry

## struct `TranscriptionSegmentRecord : Codable, FetchableRecord, PersistableRecord, Identifiable`

Database record for individual transcription segments
Stores the actual transcribed text with speaker and timing info
Also serves as local cache for transcript segments synced from backend

## struct `TranscriptionSessionWithSegments`

Combined session and segments data for upload

## enum `TranscriptionStorageError : LocalizedError`

Errors for TranscriptionStorage operations

## extension `TranscriptionSessionRecord`

### `hasHydratableServerFields(from conversation: ServerConversation)`

True when the server response can fill at least one empty local server-owned field.

## extension `TranscriptionSessionRecord : TableDocumented`

## extension `TranscriptionSegmentRecord : TableDocumented`

## extension `TranscriptionSegmentRecord`

### `toTranscriptSegment()`

Convert back to TranscriptSegment for UI display.

## extension `TranscriptionSessionRecord`
