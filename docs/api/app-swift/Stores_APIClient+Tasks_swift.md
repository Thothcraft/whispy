# `APIClient+Tasks.swift`

<small>`Stores/APIClient+Tasks.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Stores/APIClient+Tasks.swift)</small>

## struct `ActionItemIdsResponse : Decodable`

Response wrapper for GET v1/action-items/ids (lightweight reconcile source).

## struct `LegacyConversationRecoveryPage : Decodable, Equatable, Sendable`

One bounded page from the marker-scoped legacy task recovery endpoint.
`nextCursor` is present only when `hasMore` is true, so callers can make
finite forward progress without marking recovery complete mid-sweep.

## extension `APIClient`

## struct `BatchDeletePartialFailure : Error`

## struct `DatedActionItemsScanResult : Sendable`

## struct `BatchDeleteRequest : Encodable`

## struct `BatchDeleteResponse : Decodable`

## struct `ScoreUpdate : Encodable`

## struct `BatchRequest : Encodable`

## struct `StatusResponse : Decodable`

## struct `SortUpdate : Encodable`

## struct `BatchRequest : Encodable`

## struct `StatusResponse : Decodable`
