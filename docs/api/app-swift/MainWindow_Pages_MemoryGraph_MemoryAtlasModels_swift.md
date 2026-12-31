# `MemoryAtlasModels.swift`

<small>`MainWindow/Pages/MemoryGraph/MemoryAtlasModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/MemoryAtlasModels.swift)</small>

## enum `MemoryAtlasCluster : String, CaseIterable, Identifiable`

## struct `MemoryAtlasEdgePlacement : Identifiable`

## struct `MemoryAtlasNeighbourhood : Identifiable, Equatable`

A region of the map the layout found by structure rather than by type.

The relaxation already has to detect these to draw them apart. Naming them
is what turns "the dots are arranged meaningfully" into something a person
can act on: a place they can see from across the map and decide to enter.

## struct `MemoryAtlasSnapshot`

### `rankedEdges(for detailLevel: MemoryAtlasDetailLevel)`

### `center(for cluster: MemoryAtlasCluster)`

## enum `MemoryAtlasDetailLevel : Equatable`

## struct `MemoryAtlasRenderPlan`
