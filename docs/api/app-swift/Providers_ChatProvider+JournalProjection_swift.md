# `ChatProvider+JournalProjection.swift`

<small>`Providers/ChatProvider+JournalProjection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatProvider+JournalProjection.swift)</small>

## extension `ChatProvider`

### `projectJournalTurns(_ turns: [KernelJournalTurn])`

Projects a journal refresh as one visible transcript update. The kernel
can return a complete saved history in several pages; treating each row
as a live UI mutation makes startup replay visibly scroll through old
messages. Keep the journal ordered at the boundary, then publish its
complete projection atomically.

### `replace(at index: Int)`

### `projectJournalTurn(_ turn: KernelJournalTurn)`

### `kindCitationLookupReferences()`

Local memories/conversations/tasks used to bind kind-only labels such as `[memory]` when the
model copied a category name instead of the numeric marker.

### `applyKindOnlyCitationBinding(to messageId: String, base: [ChatCitationReference])`

### `bindKindOnlyCitationsIfNeeded()`

## extension `ChatProvider`

## extension `ChatMessage`

### `isProjectionEquivalent(to other: ChatMessage)`

Whether publishing `self` in place of `other` would change anything a
reader or a persisted projection could observe. Every stored field is
compared; `Citation` has no equality of its own, so its identities stand
in for it.
