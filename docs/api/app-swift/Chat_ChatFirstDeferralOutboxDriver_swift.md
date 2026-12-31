# `ChatFirstDeferralOutboxDriver.swift`

<small>`Chat/ChatFirstDeferralOutboxDriver.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatFirstDeferralOutboxDriver.swift)</small>

## struct `ChatFirstDeferralDeliveryRequest : Sendable, Equatable`

Physical transport for the T08 kernel-owned deferral outbox. It deliberately
has no relationship to desktop message reconciliation: the backend receiver
persists task-intelligence state only and never writes a Chat row.

## struct `Subject : Codable, Sendable, Equatable`

## struct `Option : Codable, Sendable, Equatable`

## enum `CodingKeys : String, CodingKey`

## struct `Question : Codable, Sendable, Equatable`

## enum `CodingKeys : String, CodingKey`

## enum `CodingKeys : String, CodingKey`

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

## extension `AgentRuntimeProcess`
