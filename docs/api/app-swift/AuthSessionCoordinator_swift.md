# `AuthSessionCoordinator.swift`

<small>`AuthSessionCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AuthSessionCoordinator.swift)</small>

## extension `Notification .Name`

## enum `AuthSessionPhase : Equatable, Sendable`

## enum `AuthDefinitiveDeathClassifier`

## class `AuthSessionCoordinator`

### `invalidateSession(reason: InvalidateReason, auth: AuthService)`

Light session invalidation: clears credentials and signed-in UI state without
the nuclear teardown performed by `AuthService.signOut()`.

### `refreshSingleFlight(auth: AuthService)`

Single-flight wrapper around forced token refresh so concurrent callers share one request.

### `ensureValidSession(trigger: EnsureValidSessionTrigger, auth: AuthService)`

Returns true when the session has a usable ID token after optional refresh.

### `resetAfterNuclearSignOut()`

### `resetAfterSuccessfulSignIn()`

## enum `InvalidateReason : String, Sendable`

## enum `EnsureValidSessionTrigger : String, Sendable`
