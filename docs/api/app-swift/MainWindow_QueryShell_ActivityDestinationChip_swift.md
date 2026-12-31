# `ActivityDestinationChip.swift`

<small>`MainWindow/QueryShell/ActivityDestinationChip.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/QueryShell/ActivityDestinationChip.swift)</small>

## enum `ActivityDestinationChip : String, CaseIterable, Identifiable`

One chip in Activity's row. Every case is a destination; none is a filter.

## struct `BrainSectionNavigation : View`

Stable peer navigation for every Brain surface. A section selection is not a drill-in, so this
row stays visible instead of making each page manufacture a way back to Activity.

## struct `BrainSectionPageLayout <Search: View, Content: View>: View`

The shared Brain page shape: the product-wide search surface above a content panel whose first
row is Brain navigation. Search stays visually and behaviorally identical to Chat, Tasks, and
Apps; section switching belongs to the thing it changes rather than decorating the query field.

## enum `BrainSectionPageMetrics`
