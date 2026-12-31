# `ItemLinkPresenter.swift`

<small>`MainWindow/ItemLinks/ItemLinkPresenter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ItemLinks/ItemLinkPresenter.swift)</small>

## enum `ItemLinkResolvedItem`

A record an item link resolved to, already shaped for its row.

## struct `ItemLinkRow : Identifiable`

One row of the item-list sheet, in URL order. `item == nil` is the muted
"No longer available" row: the record is gone, retired, or not this user's.

## struct `ItemLinkSheetState : Identifiable`

The item-list sheet's state. `rows == nil` while the records load.

## struct `ItemLinkResolver : Sendable`

Looks up the records a link names, as the signed-in user. Every lookup
answers "not available" rather than throwing: a missing, deleted, or
foreign record is a row state, not an error page.

### `resolve(_ references: [ItemLinkReference])`

Rows in exactly the order of `references`.

## extension `ItemLinkResolver`

## struct `ItemLinkNavigator`

Where an item row opens: the same detail surfaces chat links use.

### `open(_ item: ItemLinkResolvedItem)`

## class `ItemLinkPresenter : ObservableObject`

### `observeOwnerChanges(name: Notification.Name = .runtimeOwnerDidChange)`

An in-place account switch posts `.runtimeOwnerDidChange` and not
`.userDidSignOut`. Resolved rows hold the previous owner's titles, so
drop them. An unconsumed link is only ids and stays queued for the next
signed-in shell (cold launch, or a link that arrived while signed out).

### `discardResolvedSession()`

Drops titles already resolved and any lookup still in flight. Does not
clear a link that has not been consumed yet.

### `receive(_ url: URL, revealsWindow: Bool = true)`

### `consumePending()`

Called by the signed-in shell. Resolves and presents the newest link.

### `open(_ row: ItemLinkRow)`

A row tap: close the sheet, then open the existing detail surface.

### `dismiss()`
