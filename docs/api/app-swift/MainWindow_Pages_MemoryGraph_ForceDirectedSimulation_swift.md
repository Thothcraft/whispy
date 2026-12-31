# `ForceDirectedSimulation.swift`

<small>`MainWindow/Pages/MemoryGraph/ForceDirectedSimulation.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/ForceDirectedSimulation.swift)</small>

## class `GraphNode3D`

## struct `GraphEdge3D`

## class `ForceDirectedSimulation : @unchecked Sendable`

### `populate(graphResponse: KnowledgeGraphResponse, userNodeLabel: String?)`

Populate the simulation with nodes and edges from API response

### `tick()`

Run one tick of the physics simulation

### `runSync(ticks: Int)`

Run multiple physics steps synchronously (for initial layout)
Bypasses tick counting for full-speed computation. `ticks` is a
budget, not a quota — the loop exits as soon as the layout settles
(total kinetic energy below threshold for a run of steps).
Bulk layout for the initial build. Same math as `runPhysicsStep`,
but batched over contiguous value arrays: in unoptimized dev builds
the per-property class access in the hot loop is dominated by ARC
retain/release traffic, and the array form sidesteps it entirely.
Exits early when total kinetic energy plateaus while preserving the
same stability threshold the animated path uses.

### `layoutPositions()`

Snapshot of every node's settled position, for layout caching.

### `applyLayout(_ positions: [String: SIMD3<Float>])`

Restore a previously settled layout. Returns false (leaving positions
untouched for a fresh simulation) unless every node is covered.

### `addNodesAndEdges(graphResponse: KnowledgeGraphResponse, userNodeLabel: String?)`

Add new nodes and edges incrementally without clearing existing ones

### `wake()`

Wake up the simulation (reset stability counter)
