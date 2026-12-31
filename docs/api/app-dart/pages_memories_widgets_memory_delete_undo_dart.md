# `memory_delete_undo.dart`

<small>`pages/memories/widgets/memory_delete_undo.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/memories/widgets/memory_delete_undo.dart)</small>

## Functions

### `memoryIsEditable(Memory memory)`

Whether [memory] can be edited (and so deleted by swipe) in the app. Superseded, invalidated,
locked and non-fact knowledge-ledger rows are read-only: they open, but they do not edit.

### `deleteMemoryWithUndo(BuildContext context, MemoriesProvider provider, Memory memory)`

Deletes [memory] at once and offers Undo (docs/ux-contract.md §4, D5): no confirmation dialog.

The provider holds the server delete back; the delete commits when the toast closes without
Undo (timed out, swiped away or replaced by the next toast). Every memory delete — list swipe,
long-press menu, edit sheet — goes through here so they all show the same toast.

Safe to call from a sheet that closes right after: the toast is shown synchronously and the
rest only talks to [provider].
