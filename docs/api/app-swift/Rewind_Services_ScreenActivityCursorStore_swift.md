# `ScreenActivityCursorStore.swift`

<small>`Rewind/Services/ScreenActivityCursorStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Services/ScreenActivityCursorStore.swift)</small>

## class `ScreenActivityCursorStore : @unchecked Sendable`

Only owner-scoped cursors carry provenance. The retired global key is never read.

### `load(authorization: RuntimeOwnerAuthorizationSnapshot)`

### `save(_ candidate: Int64, authorization: RuntimeOwnerAuthorizationSnapshot)`

A late vector can acknowledge an older row, but never move a cursor backwards.
