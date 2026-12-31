# `APIClient+Memories.swift`

<small>`Services/APIClient/APIClient+Memories.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+Memories.swift)</small>

## enum `MemoryCategory : String, Codable, CaseIterable`

## enum `MemoryLayer : String, Codable, CaseIterable, Identifiable`

### `encode(to encoder: Encoder)`

## struct `MemoryLayerScope : Equatable`

## struct `ServerMemoryEvidence : Codable, Equatable`

Domain adapter for the generated memory-evidence DTO. Evidence is retained
only as a bounded local mirror; it is never prompt authority.

## enum `ServerMemoryEvidenceState : Equatable`

The wire field has three materially different meanings for cache sync.
An omitted field is a compatibility response, a valid field (including an
empty array) is an authoritative replacement, and an invalid field must
never erase a previously validated local mirror.

## struct `ServerMemory : Decodable, Identifiable`

### `addString(_ key: CodingKeys)`

### `addCanonicalJSON(_ key: CodingKeys, maximumCharacters: Int? = nil)`

### `addCanonicalJSONArray(_ key: CodingKeys)`

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

### `forceProcessConversation()`

Force-process the current in-progress conversation on the Python backend.
Endpoint: POST /v1/conversations (Python backend)
This is the same endpoint the mobile app uses when stopping phone mic recording.
The Python backend finds the in-progress conversation via Redis and processes it.
Returns the processed conversation on success, nil on 404 (already processed).
Throws on other errors.

### `finalizeConversation(id conversationId: String)`

Finalize a specific backend conversation id. This avoids the global Redis-backed
force-process endpoint, which can act on a newer in-progress recording after rotation.

## struct `ForceProcessConversationResponse : Decodable`

Response from Python POST /v1/conversations (force-process)

## struct `EmptyBody : Encodable`

## struct `EmptyBody : Encodable`

## extension `APIClient`

### `createConversationFromSegments(_ request: CreateConversationFromSegmentsRequest)`

Upload an already-transcribed (on-device Parakeet) conversation to the backend so it is
persisted, processed (memories/summaries), and synced to every device — the same pipeline a
cloud-transcribed conversation goes through, without the live `/v4/listen` websocket.
Endpoint: POST /v1/conversations/from-segments (Firebase-authed).

## struct `UploadSegment : Encodable, Sendable`

One transcript segment for the from-segments upload (matches backend DevTranscriptSegment).

## struct `CaptureEvidenceLineage : Encodable, Sendable`

## struct `Unit : Encodable, Sendable`

## enum `CodingKeys : String, CodingKey`

## enum `CodingKeys : String, CodingKey`

## struct `CreateConversationFromSegmentsRequest : Encodable, Sendable`

### `encode(to encoder: Encoder)`

## enum `CodingKeys : String, CodingKey`

## struct `CreateConversationFromSegmentsResponse : Decodable`

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

### `createMemoriesBatch(_ memories: [MemoryBatchItem])`

Creates many product memories in a single HTTP call.

Caller is responsible for chunking input into groups of at most
`memoriesBatchMaxSize`. Returns the created count from the server.

### `createMemoryImportBatch(_ batch: ImportEvidenceBatch)`

### `editMemory(id: String, content: String)`

Edits a memory's content

### `updateMemoryVisibility(id: String, visibility: String)`

Updates a memory's visibility

### `updateMemoryReadStatus(id: String, isRead: Bool? = nil, isDismissed: Bool? = nil)`

Updates memory read/dismissed status

### `reviewMemory(id: String, keep: Bool)`

Records the owner's verdict on a memory.

`keep: false` is the reject signal: the backend hides the memory from default
reads and drops it from the keyword index and knowledge graph. `value` is a
query parameter, not a body field — the route declares it as a bare scalar.

### `markAllMemoriesRead()`

Marks all memories as read

### `updateAllMemoriesVisibility(visibility: String)`

Updates visibility of all memories

### `deleteAllMemories()`

Deletes all memories

## struct `MemoryListPage`

## struct `Body : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `Body : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `MemoryCaptureContext : Encodable, Equatable, Sendable`

Creates a new memory (manual or extracted)

### `encode(to encoder: Encoder)`

## enum `CodingKeys : String, CodingKey`

## struct `CreateRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `BatchRequest : Encodable`

## struct `EditRequest : Encodable`

## struct `VisibilityRequest : Encodable`

## struct `UpdateReadRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `VisibilityRequest : Encodable`

## struct `MemoryLogExtractResponse : Codable, Equatable, Sendable`

## struct `ConnectorSynthesisTask : Codable, Equatable, Sendable`

One task returned by the backend connector-synthesis SSOT.

## enum `CodingKeys : String, CodingKey`

## struct `ConnectorSynthesisResponse : Codable, Equatable, Sendable`

Response of POST /v1/connectors/synthesize — the backend owns the calendar /
gmail / notes prompts, so readers only send their rows and read this back.

## struct `MemoryBatchItem : Encodable`

One item in a POST /v3/memories/batch payload. Mirrors the `Memory` model
in `backend/models/memories.py`. The server honors `category`, so batch
imports default to `.system` ("About You") rather than landing in "Manual".

## enum `CodingKeys : String, CodingKey`

## struct `BatchMemoriesResponse : Decodable`

Response from POST /v3/memories/batch. The server returns the full
created memories list; we only care about `createdCount` for onboarding
telemetry, but keep `memories` available for future callers.

## enum `CodingKeys : String, CodingKey`

## struct `BatchMemory : Decodable`

## struct `ImportEvidenceBatch : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `ImportEvidenceBatchItem : Encodable, Hashable`

### `encode(to encoder: Encoder)`

## enum `CodingKeys : String, CodingKey`

## struct `ImportEvidenceBatchResponse : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `MemoryStatusResponse : Codable`
