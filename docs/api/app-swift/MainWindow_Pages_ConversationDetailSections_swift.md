# `ConversationDetailSections.swift`

<small>`MainWindow/Pages/ConversationDetailSections.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/ConversationDetailSections.swift)</small>

## struct `ConversationActionItemsSection : View`

Action items extracted from the conversation. Nothing here is a task until the reader says so
(I1): each row carries its own "Add to Tasks", and that gesture is the only promotion path.
The row (`ConversationActionItemRow`) shows its controls on hover or focus, and keeps a task
state the reader must see (adding, added, failed, linked) on screen.

## enum `CodingKeys : String, CodingKey`

## struct `ConversationAppInsightsSection : View`

Results from apps other than the one that owns the summary.

## enum `ConversationSuggestedAppsDisclosure`

## struct `ConversationSuggestedAppsSection : View`

Apps with memory capability that have not produced a result for this conversation yet.

## struct `AppResultCard : View`

## struct `SuggestedAppCard : View`
