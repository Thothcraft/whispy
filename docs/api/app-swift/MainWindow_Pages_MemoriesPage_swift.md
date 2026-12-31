# `MemoriesPage.swift`

<small>`MainWindow/Pages/MemoriesPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoriesPage.swift)</small>

## extension `Notification .Name`

## enum `MemoryTag : String, CaseIterable, Identifiable`

Memory categories for filtering. Mirrors the mobile app: filtering is driven
purely by the backend `category` field (no tag-derived pseudo-categories), so
desktop and mobile stay in lockstep. Labels match mobile exactly.

### `matches(_ memory: ServerMemory)`

Check if a memory matches this category (by backend category, like mobile).

## enum `MemoryLayerFilter : String, CaseIterable, Identifiable`

## enum `MemoryPageProjection`

Selects which snapshot is allowed to populate the visible memory page.
A successful server response is authoritative even when it is empty; the
local cache remains durable sync state, not an implicit extension of the
account projection.

## enum `Source`

## class `MemoriesViewModel : ObservableObject`

### `tagCount(_ tag: MemoryTag)`

Count memories for a specific tag (uses cached value)

### `handleConversationDeleted(_ conversationId: String)`

After conversation delete (server cascade retract + local cache purge).

### `resetSessionState()`

### `refreshMemoriesIfNeeded()`

Refresh memories if already loaded (for auto-refresh).

The automation bridge invokes this immediately before a lifecycle-scoped
SQLite search. Await an active initial/paginated load first so that search
cannot observe the stale capability projection which that load is about to
replace.

### `memories(withIDs ids: [String])`

Resolve specific memories by id for surfaces that cite them — today the
Brain Map inspector, which asks for the memories behind an entity.

Reads the local cache rather than `memories`. The visible array is one
page of a tier-filtered, device-scoped browse, so a cited memory is
routinely absent from it even though it is fully synced: the inspector
reported "not loaded yet" for evidence that was on disk the whole time.
Unsynced local-only rows still resolve because the cache holds them too;
the visible page is only a last-resort fallback for a cache read failure.

### `loadMoreFiltered()`

Load more filtered/search results (pagination within already-queried results)

### `loadMemories()`

Load memories using local-first pattern:
1. Load from local cache first (instant display)
2. Fetch from API in background
3. Update UI with API data
4. Sync to local cache in background

### `loadMemoriesIfNeeded()`

### `reconcileCacheIfNeeded()`

Reconcile the local SQLite cache against the backend, the source of truth.

The cache diverges two ways: stale categories after the server-side category
cleanup, and "orphan" rows whose backendId no longer exists because the
memory was deleted somewhere else. Re-pulling fixes categories through the
normal upsert; pruning fixes orphans, and is the only thing that makes a
delete performed on another device take effect here.

Pruning is scoped, not blanket. The earlier version pulled the default scope
and then refused to prune, because pruning a default-scope pull would delete
Archive rows the endpoint omits by design. The fix is to make the pull cover
what the prune claims: `includeArchive` widens it to every tier, so the
keep-set and `MemoryLayerScope.allIncludingArchive` describe the same
population. `softDeleteSyncedOrphans` only touches rows with a non-nil
backendId, so local-only memories that were never synced are never pruned.

Absence is authoritative whenever the pull was complete — including a
complete pull that returned nothing. A failed or unauthorized read throws
and never reaches the prune; a truncated pull returns early above. An
empty complete pull means the account is empty, and an empty keep-set is
what clears zombie rows a wiped account keeps rendering from the cache.

Every write is fenced to the owner that captured the authorization
snapshot: an account switch mid-pull reopens `databasePool()` for the new
owner, so an unfenced sync or prune would write the previous owner's rows
into — or tombstone them out of — the new owner's store. A fence mismatch
aborts without pruning and without latching, so the new owner's own
reconcile runs clean.

Runs once per launch rather than once per user: a delete on another device
can happen at any time, so a permanent one-shot latch would converge the
cache once and then let it drift again for the life of the install.

A truncated pull no longer parks the prune until the next launch: the run
schedules a bounded in-launch retry (see
`MemoriesViewModel+ReconcileRetry.swift`) that re-enters this function, so
every guard — latch, fresh cursor, owner fencing — runs again per attempt.
Only a complete run latches; an exhausted run is held until next launch.

### `ownerStillAuthorized()`

### `loadMoreIfNeeded(currentMemory: ServerMemory)`

Load more memories (pagination) - triggered by scrolling near end

### `loadMore()`

Explicitly load more memories (for button tap)
Uses local-first: try local cache first, then API

### `createMemory()`

### `reviewMemory(_ memory: ServerMemory, keep: Bool)`

Records the owner's keep/reject verdict for a memory.

Rejecting hides the memory from default reads server-side and drops it from the
keyword index and knowledge graph, so the row will be gone after the next load.
The verdict is kept locally until then rather than removing the row immediately,
so a review pass stays legible while it is in progress.

### `deleteMemory(_ memory: ServerMemory)`

### `undoDelete()`

### `confirmDelete()`

### `saveEditedMemory(_ memory: ServerMemory)`

### `refreshSelectedMemory()`

Re-reads the open memory after it changes on the server.

`selectedMemory` holds a value copy, and `ServerMemory.content` is
immutable, so a successful edit left the detail panel rendering the text
the user had just replaced. As a modal that dismissed on save this was
invisible; as a persistent side panel it reads as "Save did nothing".

### `openMemory(id: String)`

### `toggleVisibility(_ memory: ServerMemory)`

### `makeMemoriesPrivate(scope: MemoryLayerScope? = nil)`

### `makeMemoriesPublic(scope: MemoryLayerScope? = nil)`

### `deleteMemories(scope: MemoryLayerScope? = nil, archiveAcknowledged: Bool = false)`

### `registerAutomationActions()`

## struct `MemoriesPage : View`

## struct `MemoryDetailPanel : View`

Right-hand inspector for one memory.

Deliberately unsized: it fills whatever column the Memories page gives it.
The earlier version was a modal sheet pinned to 450×600, and reusing it as
a panel meant its content laid out at 450pt inside a 360pt column and was
clipped mid-word, while its 600pt background stopped short of the window.

Structurally a sibling of the Brain Map's inspector — same header, same
uppercase section rhythm — because they are two views of the same thing and
switching between them should not feel like switching apps.
