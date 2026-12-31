# `AuthService.swift`

<small>`AuthService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AuthService.swift)</small>

## extension `Notification .Name`

## class `AuthService`

### `postNameDidUpdate()`

Notify observers (onboarding) that the user's name is now known. Posted on
the main queue since it drives UI. Observers re-read `givenName` themselves.

### `beginSessionAttempt()`

### `currentSessionAttempt()`

### `isSessionAttemptCurrent(_ attempt: AuthSessionAttempt)`

### `invalidateSession(reason: AuthSessionCoordinator.InvalidateReason)`

Clears tokens and signed-in UI state without onboarding wipe, capture stop,
or storage cache teardown. Use for expired/revoked credentials.

### `performLightSessionInvalidation()`

Internal hook for `AuthSessionCoordinator` — not a user-facing sign-out.

### `configure()`

### `armRestoringPhaseWatchdog(attempt: AuthSessionAttempt, timeout: TimeInterval = 5.0)`

The one guaranteed escape from the restoring phase.

Every fenced exit in the restore flow is silent (`validateRestoredSessionNow`,
`refreshIdToken`, and the `saveAuthState`/`commitRestoredSession` commits all
return without a transition when the attempt is no longer current), and any
newer session attempt — including the restore flow's own invalidation
branches — defuses an attempt-gated watchdog. Gating on the attempt therefore
made the watchdog defusable by exactly the interleaving it exists for: three
dev launches hung in `.restoring` for their whole session with the launch
attempt superseded and no further auth log after the listener's skip line.
The phase alone decides now: while the app still reports restoring, the
watchdog resolves it to the recoverable state (the same landing the old
watchdog produced whenever it was not defused). A user-driven sign-in that
is still running defers the resolution via `isLoading`, and a superseded
launch attempt is named in the log so the next occurrence names its race.

### `bootstrapLocalHarnessAuthIfNeeded()`

### `retryRestoredSession()`

### `signInWithApple()`

### `signInWithGoogle()`

### `handleOAuthCallback(url: URL)`

### `cancelSignIn()`

### `getNameFromFirebase()`

Try to get name from Firebase user (after OAuth sign-in)

### `loadNameFromBackendIfNeeded()`

Load name from backend profile (Firestore) first, then fall back to Firebase Auth.
This handles cases like Apple Sign-In where Firebase Auth displayName may be empty
but the user already has a name stored in Firestore from a previous sign-up.

### `saveTokens(idToken: String, refreshToken: String, expiresIn: Int, userId: String)`

### `clearTokens()`

### `expireStoredTokenForAutomation()`

AUTH-03 test seam (**non-prod only**): force the stored idToken's expiry into the
past by re-saving the CURRENT tokens through `saveTokens` — the same storage path
the app really uses — so a harness can then relaunch and prove the app refreshes an
expired idToken *without signing the user out*.

Why this exists: the tokens moved to the secret store, so the old harness trick of
`defaults write <bundle> auth_tokenExpiry -float 1000` now tampers a key the app
no longer reads — the probe silently measured nothing and reported a false
regression. Going through `saveTokens` keeps the seam correct for BOTH backends
(secret store and the UserDefaults fallback) and is inert if the storage changes again.

`expiresIn: 0` lands at `now - 300` (saveTokens subtracts the 5-min buffer), i.e.
already expired. Token material never leaves the process — only a redacted status.

### `tokenStatusForAutomation()`

AUTH-03 test seam (**non-prod only**): read-only token status. Reports which
backend actually holds the tokens and whether the stored idToken is currently
expired, so a harness can assert "expired -> relaunch -> refreshed, still signed
in" against the REAL storage instead of a UserDefaults key that may not be in use.
Presence/expiry booleans only — never token material.

### `getIdToken(forceRefresh: Bool = false)`

### `getAuthHeader(forceRefresh: Bool = false)`

### `fetchConversations()`

Fetches and logs user conversations (called after sign-in or on startup)

### `signOut(acceptedAccountDeletion: Bool = false)`

## struct `TokenStorageHooks`

## struct `TokenRefreshHooks`

## enum `BrokerCredential`

## struct `TokenExchangeResult`

## struct `FirebaseTokenResult`

## enum `AuthError : LocalizedError`

## Functions

### `authorizationController(controller: ASAuthorizationController, didCompleteWithError error: Error)`

### `presentationAnchor(for controller: ASAuthorizationController)`
