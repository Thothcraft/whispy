# `ChatProvider+HarnessReset.swift`

<small>`Providers/ChatProvider+HarnessReset.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatProvider+HarnessReset.swift)</small>

## extension `ChatProvider`

### `automationResetChatForHarness()`

Harness-only chat reset that awaits backend deletion before returning.
Returns an error message when backend deletion fails so E2E flows don't
proceed against stale persisted messages.

### `resetChatForAuthorizedHarness(journalAlreadyCleared: Bool = false)`

Completes a harness reset after its non-production automation entrypoint
has established eligibility. The main-chat transaction sets
`journalAlreadyCleared` only after its authoritative owner-scoped control
clear has succeeded for the active surface.

### `automationResetMainChatForHarness()`

Reset isolation must clear the same kernel-owned surface the flow will
exercise. Fault bundles intentionally have no authenticated owner, so
establish a temporary non-production owner for this transaction rather
than bypassing the owner boundary or carrying a synthetic session forward.

### `performMainChatHarnessResetTransaction()`

Performs the owner-scoped reset transaction after the automation entrypoint
has established that the bundle is non-production.
