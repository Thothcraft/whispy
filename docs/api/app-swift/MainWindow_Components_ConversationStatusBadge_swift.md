# `ConversationStatusBadge.swift`

<small>`MainWindow/Components/ConversationStatusBadge.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ConversationStatusBadge.swift)</small>

## struct `ConversationStatusBadge : View`

Small inline pill that surfaces *why* a conversation has no real title
(processing, locked, failed) instead of letting "Untitled" lie about all
three cases. Returns nil-equivalent (EmptyView) when the conversation is
in its normal titled state.
