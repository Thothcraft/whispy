# `page.dart`

<small>`pages/memories/page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/memories/page.dart)</small>

## class `MemoriesPage extends StatefulWidget`

## class `MemoriesPageState extends State<MemoriesPage> with AutomaticKeepAliveClientMixin`

### `_createMemory(MemoriesProvider provider)`

### `dispose()`

### `initState()`

### `setState(()`

### `_buildEmptyState(MemoriesProvider provider)`

### `build(BuildContext context)`

### `_buildShimmerMemoryList()`

### `_showQuickEditSheet(BuildContext context, Memory memory, MemoriesProvider provider)`

### `scrollToTop()`

### `_showMemoryManagementSheet(BuildContext context, MemoriesProvider provider)`

## class `MemoryMindMapPreview extends StatelessWidget`

The mind map preview at the top of Memories: a compact skeleton while the graph loads, a
zoomed-out, non-interactive graph that opens the full graph on tap, or one Try Again row when
it fails. It loads on its own; the list below never waits on it.

### `build(BuildContext context)`
