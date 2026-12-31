# `ConversationDetailHeader.swift`

<small>`MainWindow/Pages/ConversationDetailHeader.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/ConversationDetailHeader.swift)</small>

## enum `ConversationDetailMeta`

The header's secondary line, computed once so the view stays a layout.

## struct `ConversationDetailHeader <BannerInset: View, Recordings: View, Trailing: View>: View`

Title bar and page actions for one conversation, shared by the summary and transcript panes
so switching panes never loses the title, the way back, or the actions.

Two rows and nothing else. Row one is identity and control: back, emoji, title, the pane
switch, and the three actions a reader reaches for (star, share, more). Row two is one
secondary line of facts — when, how long, who, what, where it is filed — ending in the
device stack when more than one device recorded the event. Anything rarer lives in the
overflow menu, which keeps the one red action off the page until it is asked for.

## struct `ConversationDetailPaneSwitch : View`

Summary / Transcript as one segmented capsule, sized to sit in the title row.

## struct `DetailSectionHeader <Trailing: View>: View`

Section heading inside the summary pane: a glyph, a title, an optional count, and the
section's own control on the trailing edge.

## extension `DetailSectionHeader where Trailing == EmptyView`

## struct `DetailQuietButtonLabel : View`

A quiet text button in a section header ("Change", "Reprocess").

## Functions

### `makeBody(configuration: Configuration)`
