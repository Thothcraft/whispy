# `memories_provider_deletion.dart`

<small>`providers/memories_provider_deletion.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/memories_provider_deletion.dart)</small>

## class `_MemoryDeletion`

One owner/session-bound Undo or in-flight request. Replacing a toast does
not replace the earlier request's suppression, rollback or failure callback.

## extension `_MemoriesProviderDeletion on MemoriesProvider`

### `_visibleMemories(Iterable<Memory> rows)`

### `_commitMemoryDeletion(String? id)`

### `_finishMemoryDeletion(_MemoryDeletion deletion)`

### `_undoMemoryDeletion(String? id)`

### `_trackMemoryCreation(Memory draft)`

### `_applyCreatedMemory(String pendingId, Memory serverMemory)`
