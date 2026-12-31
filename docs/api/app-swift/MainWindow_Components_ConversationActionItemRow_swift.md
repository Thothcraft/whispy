# `ConversationActionItemRow.swift`

<small>`MainWindow/Components/ConversationActionItemRow.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ConversationActionItemRow.swift)</small>

## enum `ActionItemTaskState : Equatable, Sendable`

Where one summary action item stands relative to the reader's task list.

## enum `ActionItemRowActionVisibility`

Which trailing controls an action-item row draws.

A summary can list fifteen items; the same two buttons on every row is a wall. The controls
appear for the row under the pointer or holding keyboard focus. A row whose task state is
something the reader has to see — added, in flight, failed, or linked — keeps that control up.
Hidden controls keep their space, so revealing them never reflows the row.

## struct `ActionItemRowMetadata : Equatable`

What an action-item row says under its description: owner and due date on one line, the
context on its own line. Each is absent rather than "Unknown", so an item with none of them is
just its description. The web share page and the mobile note use the same layout.

## struct `ConversationActionItemRow : View`

One action item in a conversation summary. It draws no card of its own: the Action Items
section groups its rows in one card with separators.
