# `AttentionLedgerStore.swift`

<small>`MainWindow/Conversations/AttentionLedgerStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Conversations/AttentionLedgerStore.swift)</small>

## struct `AttentionLedgerItem : Decodable, Identifiable`

The attention ledger owns eligibility; Home noise is never an attention predicate.
Future kinds decode as display-only so clients and backend can land independently.

## enum `CodingKeys : String, CodingKey`

## struct `AttentionLedgerRetry : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `AttentionLedgerPage : Decodable`

## extension `APIClient`

### `getAttentionLedger()`

## class `AttentionLedgerStore : ObservableObject`

### `reset()`

### `refresh()`

### `retry(_ item: AttentionLedgerItem)`
