# `task_card_block.dart`

<small>`pages/chat/widgets/content_blocks/task_card_block.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/content_blocks/task_card_block.dart)</small>

## class `TaskCardBlock extends StatefulWidget`

Renders a `taskCard` block as a live, toggleable task row.

The tasks API is list-only (there is no fetch-by-id), so the card resolves
against the loaded [ActionItemsProvider] list and mirrors the macOS states:
loading while the list is still hydrating, unavailable once it has loaded
without the task.

## class `_TaskCardBlockState extends State<TaskCardBlock>`

### `initState()`

### `_resolve(ActionItemsProvider provider)`

### `_toggle(ActionItemsProvider provider, ActionItemWithMetadata item)`

### `build(BuildContext context)`
