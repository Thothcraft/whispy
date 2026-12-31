# `ItemLinkListSheet.swift`

<small>`MainWindow/ItemLinks/ItemLinkListSheet.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ItemLinks/ItemLinkListSheet.swift)</small>

## struct `ItemLinkListSheet : View`

The "N items" sheet an item-list link opens. Rows keep the link's order;
each opens the same detail surface its kind opens everywhere else.

## struct `ItemLinkRowView : View`

One row. Available rows share the Spine conversation row's grammar — a
round tile, a one-line title, a secondary line — on the row-fill wash the
design system uses for hover and selection. Unavailable rows are muted and
inert.

## struct `ItemLinkRowPresentation : Equatable`

Row text, kept out of the view so its wording is testable.
