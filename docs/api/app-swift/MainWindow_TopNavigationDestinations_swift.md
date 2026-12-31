# `TopNavigationDestinations.swift`

<small>`MainWindow/TopNavigationDestinations.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/TopNavigationDestinations.swift)</small>

## enum `ShellDestination : Int, CaseIterable, Identifiable`

Every established destination the main window owns, and **how you get to it now**.

This exists so "the bar lost its menu and stranded nothing" is a value a test can hold rather than
a claim about a `body`. `reach` is the interesting half: it names the one mechanism responsible for
each destination, so a future edit that removes a pill has to move the destination somewhere else
explicitly instead of quietly deleting the only way in.

## enum `Reach : Equatable`

The one mechanism that reaches a destination. Not a description of the UI — a claim about
reachability that `ShellDestination.unreachable` checks.

## struct `TopNavigationItem : Identifiable, Equatable`

## enum `TopNavigationRoutes`

## struct `TopNavigationDestinationBadges : Equatable`

The `+N` counts the row carries, one per pill that owns them.

Split rather than summed onto one pill: while `Tasks` lived inside the retired `Library` menu, a
single badge on that pill was the only honest place to put a task count. Now that `Tasks` is its
own pill, a task counted on the hub's pill would send you to the wrong page.

### `count(forNavItemIndex index: Int)`

## struct `TopNavigationDestinationRow : View`

The bar's left half: the mark, then one pill per destination.

It takes plain values rather than the app's view models, which is what lets the layout test host
the *real* row — real labels, real icons, real badges — and prove it fits the narrowest window.

## enum `TopNavigationPillMetrics`

## struct `TopNavigationPill : View`

One destination. **It hugs its own label** rather than taking a width from a table keyed by rail
index: five pills whose widths were guessed one at a time is how a row that fitted in a mockup
stops fitting once a badge appears on two of them.
