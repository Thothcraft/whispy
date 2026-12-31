# `AccountCutoverControl.swift`

<small>`AccountCutover/AccountCutoverControl.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AccountCutover/AccountCutoverControl.swift)</small>

## enum `AccountCutoverState : String, Codable, Sendable`

Server-authoritative whole-account cutover control projection.

LIFECYCLE: permanent

## enum `AccountCutoverClientAction : String, Codable, Sendable`

## enum `OfflineQueueInstruction : String, Codable, Sendable`

## struct `AccountCutoverControl : Codable, Equatable, Sendable`

## enum `CodingKeys : String, CodingKey`

## class `AccountCutoverGenerationAuthority : @unchecked Sendable`

Synchronous, sendable view of the server control generation for delayed
owner-bound work. The manager remains the sole authority that updates this
value; the lock lets an actor recheck the same generation at its write
linearization point without reaching across isolation to read MainActor
state.

### `update(_ generation: Int)`

### `isCurrent(_ expectedGeneration: Int)`

## enum `AccountCutoverGateDecision : Equatable, Sendable`

## enum `AccountCutoverBootstrapPhase : Equatable, Sendable`

Bootstrap projection before the first authoritative control fetch for the bound owner.

## struct `AccountCutoverGate : Sendable`

### `decide(_ control: AccountCutoverControl)`

### `shouldUploadOfflineQueues(_ control: AccountCutoverControl)`

### `shouldQuarantineOfflineQueues(_ control: AccountCutoverControl)`

## enum `AccountCutoverOfflineUploadAdmission`

Shared admission for every durable desktop outbox / WAL upload path.

## class `AccountCutoverControlManager : ObservableObject`

### `installLifecycleObserversIfNeeded()`

Install activation / owner observers once and bind+refresh the current owner.

### `prepareSignedInShell()`

Awaited by the signed-in home shell before product services start.

### `bindCurrentOwnerAndRefresh()`

### `refresh()`

### `apply(_ control: AccountCutoverControl)`

### `resetForTesting()`

Test seam: force pending bootstrap without a network round-trip.
