# `ScreenCloudEntitlementService.swift`

<small>`LocalInference/ScreenCloudEntitlementService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/ScreenCloudEntitlementService.swift)</small>

## struct `EmbeddingOwnerAuthority : Sendable`

Explicit authority source; hermetic clients inject their own session authority.

## class `ScreenCloudEntitlementService : @unchecked Sendable`

Spend authority is fresh, session-bound server state, never the UI's persisted plan hint.
Peeks never await networking. Misses coalesce into one bounded background refresh.

### `invalidate()`

### `accept(_ response: UserSubscriptionResponse, authorization: RuntimeOwnerAuthorizationSnapshot)`

Also fed by launch/sign-in/checkout's existing plan fetch, without a second request.

### `peek(authorization supplied: RuntimeOwnerAuthorizationSnapshot? = nil)`

### `allowsCloud(_ authorization: RuntimeOwnerAuthorizationSnapshot)`
