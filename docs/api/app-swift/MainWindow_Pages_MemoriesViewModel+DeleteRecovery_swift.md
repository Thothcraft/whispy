# `MemoriesViewModel+DeleteRecovery.swift`

<small>`MainWindow/Pages/MemoriesViewModel+DeleteRecovery.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoriesViewModel+DeleteRecovery.swift)</small>

## enum `MemoryDeleteRecovery`

Classifies a failed server memory delete and bounds its deferred retry.

The backend's account-wide destructive-operation gate answers a concurrent
delete with 409 `account_gate_busy` plus a `Retry-After` header. That answer
means "try again shortly", not "the delete is impossible" — but the old
failure path restored the row on any error, so every delete during a
retention-cleanup window visibly resurrected seconds after the user
confirmed it.

## class `MemoryDeleteRetryScheduler`

### `cancel(memoryID: String)`

Cancel `memoryID`'s pending retry only; other ids' retries survive.

### `cancelAll()`

Cancel every pending retry (sign-out / owner switch).

### `hasPendingRetry(for memoryID: String)`

Whether `memoryID` still has a retry waiting to fire.
