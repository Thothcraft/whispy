# `MemoryAtlasIslands.swift`

<small>`MainWindow/Pages/MemoryGraph/MemoryAtlasIslands.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/MemoryAtlasIslands.swift)</small>

## enum `MemoryAtlasIslands`

Turns the layout's neighbourhoods into coastlines.

A neighbourhood used to be drawn as the ellipse covering most of its
members, which is the shape of an average rather than the shape of a group.
Two of them near each other overlapped, so the map could not honestly draw
either one's edge, and a group with two lobes got a single oval spanning the
gulf between them and claiming everything in it.

This draws the territory instead. Every member spreads a little influence
around itself; each patch of canvas belongs to whichever neighbourhood has
the most influence there, and holds land at all only where that influence
clears sea level. The coast is the line where one of those answers changes.

Two properties fall out of that and are the reason for the whole approach:

- **Territories tile.** Ownership is a single winner per patch, so no two
islands overlap and a shared coast means exactly "past here, the nearest
neighbourhood is a different one". The border is true by construction,
which is what lets the map draw every one of them.
- **A neighbourhood may be an archipelago.** A group living in two places
gets two islands, because nothing forces its land to be connected. That is
the honest picture: it says the group is split, where one oval would have
claimed the water in between.

### `cross(_ a: Double, _ b: Double)`

### `connect(_ first: Int, _ second: Int)`
