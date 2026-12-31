# `AutoModelSelector.swift`

<small>`RealtimeOmni/AutoModelSelector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/RealtimeOmni/AutoModelSelector.swift)</small>

## class `AutoModelSelector`

### `refreshIfStale()`

Call at launch and once a day. No-op if a fresh pick already exists.

### `applyServerPick(_ provider: RealtimeOmniProvider)`

Lets a backend-provided pick win over the local computation.

### `refresh()`

Read the daily pick from the omi backend (which runs the Artificial
Analysis quality/speed scoring server-side, keeping the AA key off the
client). Falls back to Gemini only if we've never had a pick.
