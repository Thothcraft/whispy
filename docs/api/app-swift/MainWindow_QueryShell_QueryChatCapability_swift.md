# `QueryChatCapability.swift`

<small>`MainWindow/QueryShell/QueryChatCapability.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/QueryShell/QueryChatCapability.swift)</small>

## struct `HomeChatMenu : Equatable, Sendable`

The answer panel's overflow menu, resolved from transcript state.

Two entries are conditional and one is not: the AI-settings jump is always available because it
is about how chat is configured, not about what is currently in it — a settings door that
disappears when the transcript is empty is a door you cannot find on a fresh install, which is
exactly when you need it.

## enum `HomeChatTranscript`

The conversation as plain text, for the pasteboard.
