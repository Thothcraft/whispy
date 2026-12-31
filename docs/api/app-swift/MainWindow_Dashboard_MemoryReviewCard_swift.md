# `MemoryReviewCard.swift`

<small>`MainWindow/Dashboard/MemoryReviewCard.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/MemoryReviewCard.swift)</small>

## struct `MemoryReviewItem : Identifiable, Equatable, Sendable`

One memory the day produced, as the card addresses it.

The card renders memories, not prose. `knowledge_nuggets` is an LLM sentence about the day with
no identity behind it: the reader cannot tell Omi it is wrong, because there is nothing to be
wrong *about*. A `MemoryReviewItem` is a row in the memory store, so ✓ / ✗ / Fix are real
mutations on a real record and the verdict survives to the next extraction.

## enum `MemoryReviewSource : String, Sendable`

Where a review action happened. Bounded, and the only `source` value telemetry ever sends.

## enum `MemoryReviewVerdict : Equatable, Sendable`

What the owner said about a memory. Derived from the memory itself, never stored by the card.

Single mutation owner: the memory API owns the verdict. Nothing here is written to defaults, to
the chat row, or to the summary record — a vote on the phone and a vote on the Mac read back
through the same field.

## enum `MemoryReviewAction : String, Equatable, Sendable`

The three mutations a row can start. One value, so telemetry and the in-flight fence agree.

## struct `MemoryReviewRowModel : Equatable, Sendable`

Everything one row shows, and nothing it does not.

`live` is what the memory says; `optimistic` is the local override held only while a request is
in flight. The row draws `displayed`, so a failure that clears `optimistic` puts the row back
exactly where it was before the click rather than somewhere new.

## enum `MemoryReviewEffect : Equatable, Sendable`

What the reducer asks the caller to do. Values, not callbacks.

The desktop guide's synchronous state-machine rule exists because a callback invoked mid
transition can reduce against a half-published model. This machine cannot: `reduce` returns the
next model and an effect *description*, so the transition is complete before anything runs, and
a nested event can only arrive as another call to `reduce`.

## enum `MemoryReviewEvent : Equatable, Sendable`

## enum `MemoryReviewReducer`

Pure transition table for one row. No I/O, no actor, no view.

## protocol `MemoryReviewMutating : Sendable`

The mutations the card is allowed to make. Existing endpoints only — no new write path, and no
verdict stored anywhere but the memory.

### `review(memoryID: String, keep: Bool)`

### `edit(memoryID: String, content: String)`

## protocol `MemoryReviewStateReading : Sendable`

The live read of `user_review` / `edited`, resolved per memory id.

Throwing rather than optional-returning: "the read failed" and "nobody has voted on any of
these" are different facts, and a card that cannot tell them apart shows a settled verdict as
unreviewed and offers the controls again.

### `verdicts(for items: [MemoryReviewItem])`

## struct `LiveMemoryReviewMutator : MemoryReviewMutating`

### `review(memoryID: String, keep: Bool)`

### `edit(memoryID: String, content: String)`

## struct `LiveMemoryReviewStateReader : MemoryReviewStateReading`

Reads the verdict back out of the memory itself.

The desktop has no single-memory GET; `MemoryStorage` is the mirror the memory sync keeps in
step with the backend, and `MemoriesViewModel.refreshSelectedMemory` already treats it as
authoritative for one known id. `edited` is not on the desktop's `ServerMemory`, so a
correction is recognised the way the reader would recognise it: the stored content no longer
matches what the summary captured.

### `verdicts(for items: [MemoryReviewItem])`

## class `MemoryReviewCardStore : ObservableObject`

### `row(_ memoryID: String)`

### `loadLiveStateIfNeeded()`

Render-time read. Once per card mount: the section is chrome, not a poller.

The attempt counts only once it has actually succeeded. Marking it up front meant a cancelled
or failed read left every row reading "unreviewed" for as long as the card stayed mounted,
silently and with no way back; leaving the flag down lets the next mount try again.

### `refreshLiveState()`

### `send(_ event: MemoryReviewEvent, to item: MemoryReviewItem)`

## enum `MemoryReviewCardRegistry`
