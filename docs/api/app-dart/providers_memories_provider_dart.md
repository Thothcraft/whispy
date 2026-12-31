# `memories_provider.dart`

<small>`providers/memories_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/memories_provider.dart)</small>

## enum `MemoryCollectionView`

The default memory collection contains current memories. Ledger history is
an explicit owner view over retained historical rows.

## class `MemoriesProvider extends ChangeNotifier`

### `consumeHydrationAsk(String memoryId)`

Consume one hydration ask for [memoryId]: true while the id is still
eligible (first ask free, then retries only while loads keep failing).
Instance-scoped so `clearUserData()` restores eligibility for a new
account session.

### `canRevertSupersededFact(Memory memory)`

### `_isEligibleSupersededFact(Memory memory)`

### `_ledgerOrder(Memory a, Memory b)`

### `setCollectionView(MemoryCollectionView view)`

### `setFilterThisDeviceOnly(bool enabled)`

### `_ensureClientDeviceInitialized()`

### `setShowOnlyManual(bool showOnly)`

### `setCategory(MemoryCategory? category)`

### `setSearchQuery(String query)`

### `toggleCategoryFilter(MemoryCategory category)`

### `normalizeCategorySelection(Iterable<MemoryCategory> selection)`

### `clearCategoryFilter()`

### `clearUserData()`

### `setCategoryFilter(MemoryCategory? category)`

### `_setCategories()`

### `setConnectivityProvider(ConnectivityProvider provider)`

Set the connectivity provider to listen for connection changes

### `_onConnectivityChanged()`

### `dispose()`

### `_loadFilter()`

### `syncPendingMemories()`

Sync pending memories to server when online

### `reviewMemory(Memory memory, bool value)`

Apply an explicit user review through canonical backend authority.

The local change is optimistic so the control responds immediately, but
it is rolled back if the server rejects or cannot persist the decision.

A memory that is not in the loaded list (cold provider, truncated bulk
list, or a recap referencing an id this client never paged in) is still
reviewed by id: the request is id-addressed and the server stays the
authority, so refusing to send it would strand the recap controls.

### `revertSupersededFact(Memory memory)`

Append an authoritative current replacement for one superseded v1 fact.

This is deliberately non-optimistic: the historical row remains
untouched and no replacement becomes visible until the backend returns a
fully validated canonical row. A session change discards the late result.

### `_sameRevertSource(Memory requested, Memory current)`

### `_matchingCurrentTail(Memory source)`

### `_sameAuthoritativeReplacement(Memory current, Memory returned)`

### `deleteAllMemories()`

### `updateMemoryVisibility(Memory memory, MemoryVisibility visibility)`

### `toggleMemoryBaseline(Memory memory, bool isBaseline)`

### `editMemory(Memory memory, String value, [MemoryCategory? category])`

### `updateAllMemoriesVisibility(bool makePrivate)`
