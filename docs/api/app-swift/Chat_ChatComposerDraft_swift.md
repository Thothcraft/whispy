# `ChatComposerDraft.swift`

<small>`Chat/ChatComposerDraft.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatComposerDraft.swift)</small>

## class `ChatComposerDraft : ObservableObject`

### `setText(_ newValue: String)`

Applies a reader edit: publishes the new text, advances the revision, and
schedules the coalesced write. Restores bypass both side effects.

### `restore()`

Loads the current key's saved text without counting it as an edit.

### `activate(key nextKey: ChatDraftKey)`

Switches to another draft context and loads its saved text. A no-op when
the key is unchanged, so re-entrant context syncs never clear a live draft.

### `reset(to nextKey: ChatDraftKey)`

Drops the in-memory draft and rebinds to `nextKey` without persisting the
cleared value — used when the signed-in owner goes away.
