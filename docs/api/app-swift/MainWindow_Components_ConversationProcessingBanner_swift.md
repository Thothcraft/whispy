# `ConversationProcessingBanner.swift`

<small>`MainWindow/Components/ConversationProcessingBanner.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ConversationProcessingBanner.swift)</small>

## struct `ConversationProcessingBanner : View`

Banner above a conversation's details while its summary is still being
written. Wording follows the same clock as the list row's pill, and a
stalled pipeline gets its exit here too. A deferred (free-tier) row is
not on a clock: opening it is what started the work.
