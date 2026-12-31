# `MemoryAtlasTerritoryLabels.swift`

<small>`MainWindow/Pages/MemoryGraph/MemoryAtlasTerritoryLabels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/MemoryAtlasTerritoryLabels.swift)</small>

## struct `MemoryAtlasNeighbourhoodCaption : View`

Makes a region's name look pressable before it is pressed.

Set quietly enough to be a map label rather than a control — which is what
it should look like at rest — a caption gives a sighted user no reason to
think it does anything. Hover is where that gets said: the label lifts to
full contrast and grows a scope, the same glyph the inspector's Focus
control uses for the same act.

## enum `MemoryAtlasDismissal`

What Escape undoes on the Brain Map, one layer at a time.

The map stacks modes: you go into a place, pick something inside it, then
search from there. Collapsing all of that on one press throws away two
decisions the user did not ask to undo — and the version that cleared only
the search and the selection left the newest mode as the only one with no
keyboard way out, which is exactly backwards.

Innermost first, and nothing at all once there is nothing left: the press
then belongs to whatever is around the map. Escape backing out of a page is
how the rest of this app behaves, and a map that swallows the key
unconditionally is a page you can only leave with the mouse.

## enum `Step : Equatable`

## enum `MemoryAtlasNeighbourhoodLabels`

Where a region's name goes, and whether it goes anywhere at all.

Separate from the drawing so the tap target and the painted caption are
computed once from the same geometry. A label you can see but not press —
or press somewhere it is not — is the classic failure of hit-testing a
canvas twice.

### `ashore(_ point: CGPoint)`

## struct `Island : Equatable`

One island of one neighbourhood, on screen.

The unit is the island rather than the neighbourhood because the island
is the thing a person sees. A group that holds two separate pieces of
ground used to get a single caption over one of them, which left the
other drawn, outlined, and anonymous — an unexplained shape on the map.

## struct `Placed : Equatable, Identifiable`

## Functions

### `memoryAtlasCoastlineContains(_ rings: [[CGPoint]], _ point: CGPoint)`

Whether a point in normalized map space falls on a territory.

Even-odd, so a ring enclosed by another counts as the hole it is.
