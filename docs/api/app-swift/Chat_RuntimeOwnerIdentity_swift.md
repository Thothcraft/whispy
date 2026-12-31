# `RuntimeOwnerIdentity.swift`

<small>`Chat/RuntimeOwnerIdentity.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/RuntimeOwnerIdentity.swift)</small>

## struct `RuntimeOwnerAuthorizationSnapshot : Equatable, Sendable`

Immutable authority captured by delayed owner-bound work. Owner identity
alone is insufficient because signing out and back into the same uid must
still revoke continuations from the previous authenticated session.

## class `RuntimeOwnerAuthorizationAuthority : @unchecked Sendable`

### `beginTransition()`

### `endTransition(ownerID: String?)`

### `capture(ownerID: String?, expectedOwnerID: String?)`

## struct `RuntimeOwnerTransitionCleanupCapability : Equatable, Sendable`

Unforgeable authority for the one cleanup phase that precedes an effective
owner mutation. It can terminalize work for exactly the captured previous
owner and exactly one transition generation; it cannot authorize new work.

## extension `Notification .Name`

## enum `RuntimeOwnerIdentity`

Resolves the owner id used by kernel / continuity surfaces.

Non-production automation may temporarily override the owner for isolation
tests without rewriting Firebase `auth_userId`. Writing a synthetic uid into
`auth_userId` makes `AuthService.getIdToken()` treat real tokens as stale and
call `clearTokens()`, leaving a ghost signed-in session.

## Functions

### `begin(previousOwnerID: String?)`

### `end(_ capability: RuntimeOwnerTransitionCleanupCapability)`

### `activeCapability(forPreviousOwnerID ownerID: String)`

### `store(_ capability: RuntimeOwnerTransitionCleanupCapability)`

### `load()`

### `take()`
