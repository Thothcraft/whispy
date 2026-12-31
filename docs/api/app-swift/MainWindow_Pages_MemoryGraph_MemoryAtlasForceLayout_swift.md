# `MemoryAtlasForceLayout.swift`

<small>`MainWindow/Pages/MemoryGraph/MemoryAtlasForceLayout.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/MemoryAtlasForceLayout.swift)</small>

## enum `MemoryAtlasForceLayout`

Where an entity sits on the atlas should mean something.

The atlas used to place every node with `f(type, salienceRank, hash(id))`.
The edge list was never read, so the one thing the picture could not show
was which entities belong together — and worse, type petals actively pulled
related entities apart. A meeting and its five attendees are the most
related cluster on the map and were guaranteed to land in different petals,
rendering the strongest relationship in the graph as five long lines
crossing the canvas.

This layout inverts the rule: relatedness decides position, type only tints
and nudges. Neighbourhoods assemble themselves, which is the only way a
pattern the user did not already know can appear.

Everything here is a pure function of its input. Swift seeds string hashing
per process, so dictionary iteration order is *not* stable across launches —
every traversal that can affect a coordinate walks a sorted array instead,
or the same map would lay out differently on every start.

### `sweep(from root: String, arcStart: Double, arcWidth: Double, origin: SIMD2<Double>)`

### `cell(_ point: CGPoint) -> (Int, Int)`

## struct `Link : Equatable`

One relationship the layout should honour, whichever signal produced it.
Undirected: the layout does not care who was named first.

## enum `Role : Equatable`

How a node was placed, so the caller can render it honestly. An entity
with no relationships has not been positioned by relatedness and should
not sit in the middle of the map implying that it was.

## struct `Result`

## Functions

### `contains(_ point: SIMD2<Double>)`
