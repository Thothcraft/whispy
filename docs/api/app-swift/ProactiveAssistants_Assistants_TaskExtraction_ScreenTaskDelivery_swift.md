# `ScreenTaskDelivery.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskDelivery.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskDelivery.swift)</small>

## struct `ScreenTaskExtraction : Sendable`

## struct `ScreenTaskDeliveryCounts : Sendable`

## struct `ScreenTaskAuditEvent`

## enum `ScreenTaskDelivery`

## struct `ScreenTaskDeliveryProvenance : Equatable, Sendable`

Persist only a closed vocabulary beside content-bearing outbox metadata.

### `store(in metadata: inout [String: Any])`

## struct `ScreenTaskDeliveryCompletion : Equatable, Sendable`

Returned only by the first committed receipt, never by coalesced/replayed receipts.

### `properties(deferred: Bool)`

## enum `ScreenTaskReceiptDelivery`

Common receipt producer for immediate delivery and outbox retries; offline tests use the same emitter path.
