# `memory_review_card.dart`

<small>`widgets/components/memory_review_card.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/components/memory_review_card.dart)</small>

## enum `MemoryReviewSource`

Where a review card is rendered. Carried into analytics verbatim.

## class `MemoryReviewCard extends StatefulWidget`

"Things I learned today" — up to three memories Omi stored, each with
confirm / drop / correct controls.

The card owns no verdict state. Every row reads `userReview`/`edited` live
from [MemoriesProvider], which is the single mutation owner: a vote cast on
desktop shows here, and a vote cast here is not persisted in the chat
message or in preferences. A tap paints optimistically only until the
request returns, then the row goes back to reading the live memory.

A row whose id the provider has not loaded is still actionable: the item
carries the id and the recap text, and the provider's review and edit
requests are id-addressed. Such a row stays pending until a verdict is
written, and the card never renders untappable control chrome.

## enum `_RowState`

## class `_MemoryReviewCardState extends State<MemoryReviewCard>`

### `initState()`

### `dispose()`

### `_ensureMemoriesLoaded()`

A memory referenced by the card may not be in the provider's list (cold
provider, truncated bulk list, or an id this client never paged in).
There is no by-id read on this client, so ask the provider — the single
owner of memory state — to load its list. Hydration is best-effort: the
controls act by id regardless, and only settled verdicts need the live
row.

### `_startHydrationIfNeeded()`

### `_memoryFor(MemoriesProvider provider, String memoryId)`

### `_stateFor(MemoriesProvider? provider, Memory? memory, String memoryId)`

Live state first: an optimistic verdict only survives until its request
returns, after which `userReview`/`edited` on the memory are authoritative.

### `_statusText(_RowState state)`

### `_review(MemoryReviewItem item, Memory? memory, bool accepted)`

### `setState(()`

### `_saveEdit(MemoryReviewItem item, Memory? memory)`

### `_categoryOf(MemoryReviewItem item, Memory? memory)`

### `_standInMemory(MemoryReviewItem item)`

The mutation carrier for a row whose live memory has not been loaded:
identity (the id) plus the recap text. Only the id-addressed review and
edit requests consume it; no list-mutating provider path reads anything
else off it.

### `_contentOf(MemoryReviewItem item, Memory? memory)`

What a row displays: the live memory when it resolves, otherwise the
last correction this card persisted, otherwise the recap text.

### `build(BuildContext context)`

### `_buildRow(MemoryReviewItem item, MemoriesProvider? provider, Memory? memory)`

### `_buildEditor(MemoryReviewItem item, Memory? memory)`

### `_buildTrailing(MemoryReviewItem item, Memory? memory, _RowState state, bool editing)`
