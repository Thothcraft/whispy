# `ChatProvider+RecentFrameStaging.swift`

<small>`Providers/ChatProvider+RecentFrameStaging.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatProvider+RecentFrameStaging.swift)</small>

## enum `RecentFrameStagingLifecycle`

## class `RecentFrameStagingGate`

### `begin()`

### `end()`

Must be balanced on every exit path of a `begin()` — use `defer`.

### `settle(timeoutNanoseconds: UInt64 = 2_000_000_000)`

Waits — bounded — for in-flight stagings to land. A decode that never
returns must not hang the send: after the bound the send proceeds with
whatever has landed, exactly as it would have without the wait.

## extension `ChatProvider`

### `beginRecentFrameStaging()`

Marks the start of an asynchronous frame staging (see
`QueryShellHome.stageRecentFrame`). Must be balanced by
`endRecentFrameStaging` on every exit path.

### `endRecentFrameStaging()`

### `restoreFailedTurnAttachments(_ attachments: [ChatAttachment], turnOwner: ChatTurnOwner)`

Puts a failed turn's attachments back in the composer, so "Try again"
re-sends the same pixels instead of a caption for files that are gone.
The failed turn's exit cleanup deletes app-owned staged files, so each of
those is re-staged into a fresh app-owned file from its in-memory bytes;
user-picked files still exist and are re-added as they are.
