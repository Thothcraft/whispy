# `TaskActionItem.swift`

<small>`TaskActionItem.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/TaskActionItem.swift)</small>

## struct `TaskActionItem : Codable, Identifiable, Equatable`

Standalone action item stored in Firestore subcollection
Different from ActionItem which is embedded in conversation structured data

### `matchesTaskIdentifier(_ identifier: String)`

Accept receipts expose the canonical `task_id`; local rows key `id` to the
backend action-item id. Completing a just-accepted Suggested task must
match either.

### `retired()`

This row as the retired lane already knows it to be.

`isRetired` re-derives retirement from fields the server may not send:
the doc comment above says list responses can omit legacy `deleted` and
project retirement through canonical lifecycle status, and that status
vocabulary is open — anything outside `cancelled`/`superseded` reads as
live. A row fetched from the deleted lane is retired because of *where it
came from*, so the lane states it rather than asking the projection to
guess. Without this, a retired row round-trips into the local cache with
`deleted = false` and comes back as a live task on any machine whose
cache was built from that lane.

### `parseWireDate(_ value: String?)`

## enum `CodingKeys : String, CodingKey`
