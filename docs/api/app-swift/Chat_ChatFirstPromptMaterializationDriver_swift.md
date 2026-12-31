# `ChatFirstPromptMaterializationDriver.swift`

<small>`Chat/ChatFirstPromptMaterializationDriver.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatFirstPromptMaterializationDriver.swift)</small>

## struct `ChatFirstMaterializationReceipt : Codable, Equatable, Sendable`

Typed wire contract for T04's fetch/ack endpoint. The server owns due
timing and content; desktop only reports presence and commits receipts to
its one local journal.

## enum `CodingKeys : String, CodingKey`

## struct `ChatFirstMaterializationRejection : Codable, Equatable, Sendable`

## enum `CodingKeys : String, CodingKey`

## struct `ChatFirstMaterializationDeferral : Codable, Equatable, Sendable`

## enum `CodingKeys : String, CodingKey`

## enum `ChatFirstMaterializationWire`

## struct `ChatFirstColdStartSequenceTerminalReceipt : Codable, Equatable, Sendable`

A terminal receipt is derived only from the local main-Chat journal after
the fixed sparse script completes or the user explicitly abandons it. It
is carried beside materialization receipts through the existing server
fetch/ack boundary, never persisted as a client rollout preference.

## enum `TerminalState : String, Codable, Sendable`

## enum `CodingKeys : String, CodingKey`

## struct `ChatFirstPromptReceiptBatch : Equatable, Sendable`

## struct `ChatFirstMaterializationContext : Equatable, Sendable`

The provider vends this only while the root-sampled capability remains
admitted for the exact main-Chat owner. It is not a persisted rollout flag.

## struct `ChatFirstPromptIntent : Codable, @unchecked Sendable`

Intent blocks are immutable decoded JSON. They are immediately encoded at
the runtime boundary rather than shared as mutable Foundation collections.

## enum `Source : String, Codable, Sendable`

## enum `CodingKeys : String, CodingKey`

## struct `ChatFirstMaterializePromptsResponse : Decodable, @unchecked Sendable`

## protocol `ChatFirstPromptMaterializationDriving : AnyObject`

### `materializationContext()`

### `pendingReceipts()`

### `acknowledge(_ receipts: ChatFirstPromptReceiptBatch)`

### `materialize(_ intents: [ChatFirstPromptIntent])`

## struct `Receipt : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `ColdStartSequenceTerminalReceipt : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `Rejection : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `Deferral : Encodable`

## enum `CodingKeys : String, CodingKey`

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

## enum `ChatFirstMaterializationEndpointPolicy`
