# `ChatProvider+AutomationSnapshot.swift`

<small>`Providers/ChatProvider+AutomationSnapshot.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatProvider+AutomationSnapshot.swift)</small>

## extension `ChatProvider`

Automation-harness transcript snapshots (`main_chat_snapshot`,
`wait_main_chat_idle`, floating variants). Read-only projections of the
canonical timeline, including per-message metadata presence and the
served-model attribution the Response Context popover displays.

### `automationMainChatSnapshot(limit: Int)`

Snapshot for `main_chat_snapshot` / `wait_main_chat_idle` harness actions.

### `automationFloatingChatSnapshot(limit: Int)`

Snapshot for the floating-bar chat. It intentionally returns the same
canonical Omi chat timeline as main chat so typed notch, PTT, and
spawned-agent links can be verified from either surface.

### `automationLastFollowUpQuestion()`

The grounded follow-up question on the newest answer, or `nil` when it
carries no chip. One reader for both the snapshot field and the
`tap_chat_follow_up_chip` action, so a flow can never assert a chip the
tap would then fail to find.

### `automationChatSnapshot(limit: Int)`
