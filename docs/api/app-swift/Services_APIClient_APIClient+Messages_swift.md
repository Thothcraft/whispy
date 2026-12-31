# `APIClient+Messages.swift`

<small>`Services/APIClient/APIClient+Messages.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+Messages.swift)</small>

## struct `EmptyBody : Encodable`

Empty body for POST requests with no body

## extension `APIClient`

### `shareChatMessages(messageIds: [String])`

Share chat messages and get a shareable URL

### `field(_ name: String, _ value: String)`

### `file(_ name: String, _ fileName: String, _ mimeType: String, _ data: Data)`

### `fetchSyncJobStatus(jobId: String)`

Single GET of a sync job's status — no polling loop.

## struct `RateRequest : Encodable`

## struct `ShareRequest : Encodable`

## struct `ChatFileResponse : Codable`

Response shape for `POST /v2/files` — mirrors backend `FileChat` model.

## enum `CodingKeys : String, CodingKey`

## struct `MessageStatusResponse : Codable`

Response from rating a message

## enum `UploadLocalFilesResult : Equatable`

Outcome of POST `/v2/sync-local-files` — exactly one of `jobId` (202) or `completed` (200).

## struct `SyncLocalFilesResultResponse : Codable, Equatable`

## enum `CodingKeys : String, CodingKey`

## struct `SyncJobStartResponse : Codable, Equatable`

## enum `CodingKeys : String, CodingKey`

## struct `SyncJobStatusResponse : Codable, Equatable`

## enum `CodingKeys : String, CodingKey`

## enum `SyncJobFetchOutcome : Equatable`

## struct `SyncJobFetch : Equatable`

## struct `ShareChatResponse : Codable`

Response from sharing chat messages
