# `MemoryGraphPage.swift`

<small>`MainWindow/Pages/MemoryGraph/MemoryGraphPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/MemoryGraphPage.swift)</small>

## enum `MemoryGraphPresentationMode : Equatable`

One explicit compatibility boundary: the assertion-backed graph gets the atlas,
while the established graph remains a read-only historical projection.

## struct `MemoryGraphPage : View`

## struct `MemoryGraphSceneView : NSViewRepresentable`

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: SCNView, context: Context)`

### `makeCoordinator()`

## class `Coordinator : NSObject, SCNSceneRendererDelegate`

### `renderer(_ renderer: any SCNSceneRenderer, updateAtTime time: TimeInterval)`

## class `MemoryGraphViewModel : ObservableObject`

### `prepareGraph()`

### `prepareCanonicalAtlas()`

Load graph data for the canonical atlas without invoking the legacy
empty-graph rebuild path or paying the SceneKit simulation cost.

### `rebuildCanonicalAtlas()`

### `loadGraph()`

### `combine(_ string: String)`

### `rebuildGraph()`

### `addGraphFromStorage()`

Add new graph data from storage incrementally (used during onboarding)

### `resetSessionState()`

### `applySearch(query: String)`

The compatibility graph keeps its SceneKit renderer, but participates in the same Brain search
contract by dimming non-matching entities and their connections in place.

### `updateSimulation()`

### `shareGraph()`

## extension `KnowledgeGraphNodeType : CaseIterable`

## extension `SCNVector3`
