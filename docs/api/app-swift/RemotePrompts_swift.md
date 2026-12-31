# `RemotePrompts.swift`

<small>`RemotePrompts.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/RemotePrompts.swift)</small>

## enum `RemotePromptPolicy`

Which remote prompt (if any) is due. Pure so the trigger contract is
unit-testable. One prompt at a time; unresolved prompts are ordered by id
so the choice is deterministic across polls.

## class `RemotePromptEngine : ObservableObject`

### `start()`

### `refreshFromServer()`

### `recordQuestionAsked()`

Notification from the accepted-question seam (the manager increments the
persisted counter before calling this).

### `ownerDidChange()`

Owner transition: drop the previous account's prompt AND its fetched
specs — the server filters audience (rollout %, channel) per user, so
the old payload must never be evaluated for the new owner (a failed
refetch would otherwise show account A's prompts to account B
indefinitely). Nothing renders until an authenticated fetch for the new
owner succeeds.

### `builtInAskChanged()`

The built-in rating ask owns the bottom slot whenever it is visible.
A remote prompt that was already on screen is SUSPENDED (cleared without
a resolution) and re-offered by evaluate() once the ask resolves — the
same third question that arms the rating bar must never leave two bars
stacked in one overlay.

### `answer(value: String)`

### `openCTA()`

### `dismissCurrent()`

### `resetForTesting()`

Automation/testing hook: forget local resolutions and counters so the
real trigger path can be exercised repeatedly on a dev bundle.

## struct `RemotePromptBar : View`

Closable sticky bar above the composer rendering the active remote prompt.
