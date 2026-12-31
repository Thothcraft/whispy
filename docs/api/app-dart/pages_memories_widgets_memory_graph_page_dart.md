# `memory_graph_page.dart`

<small>`pages/memories/widgets/memory_graph_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/memories/widgets/memory_graph_page.dart)</small>

## class `GraphNode3D`

## class `GraphEdge3D`

## class `ForceDirectedSimulation3D`

### `wake()`

### `addNode(GraphNode3D node)`

### `addEdge(GraphEdge3D edge)`

### `tick()`

## class `MemoryGraphPage extends StatefulWidget`

## class `MemoryGraphPageState extends State<MemoryGraphPage> with SingleTickerProviderStateMixin, WidgetsBindingObserver`

### `_fitGraphToBounds(Size size)`

### `initState()`

### `dispose()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_runLayoutSync()`

### `setState(()`

### `_clearGraph()`

### `_populateGraph(Map<String, dynamic> data)`

### `addUniqueEdge(String sourceId, String targetId, String label)`

### `_colorForType(String nodeType)`

### `_shareGraph()`

### `_buildPreviewCard()`

### `build(BuildContext context)`

### `_buildBody()`

### `_handleTap(TapUpDetails details, Size size)`

### `_distSq(v.Vector3 a, v.Vector3 b)`

## class `GraphPainter3D extends CustomPainter`

### `paint(Canvas canvas, Size size)`

## class `_ProjectedNode`

## class `MemoryGraphSkeleton extends StatefulWidget`

The preview card's loading state: a faint, static node-and-edge sketch at the card's size. It
pulses gently a few times (not at all under Reduce Motion) and then rests, so a slow load does
not animate forever.

## class `_MemoryGraphSkeletonState extends State<MemoryGraphSkeleton> with SingleTickerProviderStateMixin`

### `didChangeDependencies()`

### `dispose()`

### `build(BuildContext context)`

## class `_GraphSkeletonPainter extends CustomPainter`

### `paint(Canvas canvas, Size size)`

## Functions

### `memoryGraphUserLabel(String givenName, AppLocalizations l10n)`
