# `AuthOwnerTransition.swift`

<small>`Auth/AuthOwnerTransition.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Auth/AuthOwnerTransition.swift)</small>

## extension `AuthService`

### `preservedReauthOwnerId(from defaults: UserDefaults = .standard)`

Owner uid preserved after light invalidation: signed-out boolean cleared but
`auth_userId` remains until the user completes re-authentication.

### `restorePreservedReauthOwner(email: String?)`

### `handleFirebaseNilUserWithoutSavedSignedIn()`

### `clearPersistedAuthState(attempt: AuthSessionAttempt)`
