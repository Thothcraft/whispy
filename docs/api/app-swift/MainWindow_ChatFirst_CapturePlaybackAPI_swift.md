# `CapturePlaybackAPI.swift`

<small>`MainWindow/ChatFirst/CapturePlaybackAPI.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/CapturePlaybackAPI.swift)</small>

## struct `CaptureAudioPrecacheResponse : Decodable, Equatable`

Typed wire contracts for the existing sync-audio endpoints. They live next
to the archive rather than extending the generated surface because the
current OpenAPI describes these payloads as `OmiAnyCodable`.

## enum `CodingKeys : String, CodingKey`

## struct `CaptureAudioURLFile : Decodable, Equatable, Identifiable`

## enum `CodingKeys : String, CodingKey`

## struct `CaptureAudioURLSpan : Decodable, Equatable`

## enum `CodingKeys : String, CodingKey`

## struct `CaptureAudioURLArtifact : Decodable, Equatable`

## enum `CodingKeys : String, CodingKey`

## struct `CaptureAudioURLsResponse : Decodable, Equatable`

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

### `precacheCaptureAudio(conversationID: String)`

Requests backend-side preparation only. Signed URLs are intentionally
never logged or persisted by this client.

### `captureAudioURLs(conversationID: String)`
