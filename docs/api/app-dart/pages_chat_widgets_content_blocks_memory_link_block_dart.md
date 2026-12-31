# `memory_link_block.dart`

<small>`pages/chat/widgets/content_blocks/memory_link_block.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/content_blocks/memory_link_block.dart)</small>

## class `MemoryLinkBlock extends StatefulWidget`

Renders a `memoryLink` block.

Resolves against the shared memory view and refreshes a missing reference,
including when chat saves a memory after the view was loaded. A bounded or
failed collection read cannot establish that an individual memory was
deleted, so unresolved references keep an explicit retry.

## class `_MemoryLinkBlockState extends State<MemoryLinkBlock>`

### `_resolve(MemoriesProvider provider)`

### `initState()`

### `didUpdateWidget(covariant MemoryLinkBlock oldWidget)`

### `_scheduleHydration()`

### `build(BuildContext context)`
