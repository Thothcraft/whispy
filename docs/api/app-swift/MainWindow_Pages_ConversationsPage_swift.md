# `ConversationsPage.swift`

<small>`MainWindow/Pages/ConversationsPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/ConversationsPage.swift)</small>

## enum `ConversationSearchResultFilter`

Applies the list query's refinements to remote text-search results.

The search endpoint only accepts text, so search results must pass through
this same local predicate as the list's cached/server rows. Keeping the
predicate pure also means a filter change immediately updates an already
visible search without starting a second request.

## struct `ConversationsPage : View`

### `present(_ conversation: ServerConversation)`

## enum `ConversationMergeSelection`

Pure selection logic for the conversation multi-select / merge feature.
Kept free of view state so it is unit-testable and so "Select All" is always
scoped to the list the user is actually looking at.
