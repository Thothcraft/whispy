# `SiriIndexHooks.swift`

<small>`SiriIntegration/SiriIndexHooks.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/SiriIntegration/SiriIndexHooks.swift)</small>

## actor `SiriIndexBatcher`

Coalesces sync mutations into at most 200 ids per Spotlight write. A single
drain per owner also prevents overlapping cache reads during large syncs.

## enum `Kind : Hashable, Sendable`

### `enqueue(owner: String, kind: Kind, ids: [String])`

### `waitUntilIdle(owner: String)`

## enum `SiriIndexHooks`

Bridges committed local store mutations to Spotlight without making a cache
write depend on a best-effort system index write.
