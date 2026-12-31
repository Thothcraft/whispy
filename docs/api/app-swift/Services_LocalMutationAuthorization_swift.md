# `LocalMutationAuthorization.swift`

<small>`Services/LocalMutationAuthorization.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/LocalMutationAuthorization.swift)</small>

## enum `LocalMutationAuthorizationError : Error, Equatable`

## actor `EffectiveOwnerTransitionFence`

Serializes effective-owner transitions against owner-bound local commits.

A transition reserves the fence as soon as it arrives, so later mutations
cannot starve it. Mutation leases do not hold a thread-owned lock while an
async database write is running; the actor only tracks their identities.
This also lets MainActor auth/automation transitions suspend instead of
blocking the main thread while SQLite finishes a physical commit.

### `releaseMutationLease(_ lease: MutationLease)`

### `waitUntilTransitionIsPending()`

Deterministic concurrency seam used by behavioral tests. Returning means
an exclusive owner transition is queued behind at least one active commit
lease; no wall-clock polling is needed.

### `waitUntilMutationIsPending()`

Deterministic concurrency seam used by behavioral tests. Returning means
at least one mutation is parked behind the exclusive transition phase.

## struct `MutationLease : Sendable`

## struct `LocalMutationAuthorization : Sendable`

A capability fence that is re-evaluated inside the actual storage
transaction, after actor/queue scheduling. Callers may preflight for fast
failure, but only `require()` at the mutation boundary authorizes a write.
