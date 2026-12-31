# `HomeDailySummaryStore.swift`

<small>`MainWindow/Dashboard/HomeDailySummaryStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/HomeDailySummaryStore.swift)</small>

## class `HomeDailySummaryStore : ObservableObject`

### `refreshIfNeeded()`

Refresh when the hub appears, but not on every re-render.

### `refresh()`

### `upsert(_ record: DailySummaryRecord, isOwnerStillCurrent: () -> Bool)`

Publish a record the user just generated or regenerated so the timeline updates in place.

`isOwnerStillCurrent` is the fence captured *before* the request that produced `record`.
INV-AUTH-1: generation is a network round trip that outlives an account switch, and
`.runtimeOwnerDidChange` only clears what is already here — a late result would otherwise
repopulate this shared store with the previous owner's recap and render it to the new one.

### `captureOwnerFence() -> (() -> Bool)`

Fence for a request this store did not issue, captured at call time.
Callers hold it across their own await and hand it back to `upsert`.
