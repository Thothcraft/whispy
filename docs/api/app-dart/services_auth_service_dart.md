# `auth_service.dart`

<small>`services/auth_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/auth_service.dart)</small>

## class `_FirebaseAuthTokenGateway implements AuthTokenGateway`

### `forceRefresh()`

## class `AnonymousSourceMigration`

Source-bound proof captured before a credential-collision sign-in replaces
the anonymous Firebase user.

## class `ProviderLinkResult`

The outcome of linking an external provider.

A credential collision signs in to the already-linked destination account
inside [AuthService]. The caller must use [anonymousSourceMigration], rather
than inspecting FirebaseAuth.currentUser after that switch, to migrate the
anonymous source data.

## class `AuthService`

### `installLocalHarnessTokenGateway(AuthTokenGateway gateway)`

Replaces the production Firebase token gateway on the **singleton** for
the local hermetic journey lane (SCA-488).

The gateway is an external-I/O boundary — installing a synthetic one
fakes Firebase token I/O, never a product decision: every caller
(`getIdToken`, refresh retries, session expiry) keeps running its real
logic against the gateway. The full-stack simulator lane does NOT use
this: it signs in through real FirebaseAuth against the local Auth
emulator. Debug-only and local_dev-profile-gated; assertions fail in
production-family builds instead of installing.

### `_prepareSiriBestEffort()`

### `isSessionSnapshotCurrent(AuthSessionSnapshot snapshot)`

### `_recordProductionTelemetry(String eventName, Map<String, dynamic> properties)`

### `isSignedIn()`

Routes through the token gateway so the declared Firebase I/O seam
covers identity reads too: the production gateway still answers from
FirebaseAuth; the local hermetic harness answers from its synthetic
principal. No behavior change for real builds.

### `getFirebaseUser()`

### `signInWithGoogleMobile()`

Google Sign In using the standard google_sign_in package (iOS, Android)

### `generateNonce([int length = 32])`

Generates a cryptographically secure random nonce, to be included in a
credential request.

### `sha256ofString(String input)`

Returns the sha256 hash of [input] in hex notation.

### `signInWithAppleMobile()`

Throws the Apple or Firebase error unchanged so the caller can tell a
cancel from a real failure and report its code.

### `signOut() => runAccountMutation(()`

### `signOutForAccountSwitch() => runAccountMutation(()`

Credential collision and provider switching preserve their existing
non-Siri cache behavior, while fencing native Siri before Firebase exits.

### `_invalidateRefreshes()`

### `handleAuthUserChanged(String? uid)`

### `markAuthenticatedUser(String uid)`

### `_clearCachedAuth()`

### `_clearCachedIdentityAndAuth()`

### `getIdToken()`

Compatibility for sign-in/onboarding callers that only need the token.
Authenticated HTTP must use [refreshIdToken] so failure classes are kept.

### `_scheduleLocalDevRecovery()`

Recover a local-development session by minting a new token instead of
refreshing the old one.

Local dev has an escape hatch production does not: the harness mints a fresh
custom token on demand, so a session can be *replaced* rather than
refreshed. That matters because `getIdTokenResult(true)` is not reliable
against the Auth emulator — measured on iPhone 17 Pro / iOS 27.0 the forced
refresh never returned, while `signInWithCustomToken` against the same
emulator succeeded every time.

Scheduled rather than awaited, and deliberately off the current call stack.
An earlier version awaited it inline from [getIdToken] and **deadlocked on
device**: the recovery re-enters sign-in from inside the refresh call stack,
and the probe showed it entering `signInWithLocalDevToken()` and never
returning — no HTTP request ever left the app — while the identical call
from the sign-in button succeeds. The caller therefore gets its failure
immediately, and the *next* request picks up the re-minted session.

Deliberately narrow: `local_dev` only, only after a transient refresh
failure, and re-entrancy guarded. Production is untouched — a failed refresh
must stay a failed refresh there, because silently re-authenticating would
hide exactly the signal an expired or revoked session is meant to give.

### `refreshIdToken()`

### `_refreshIdTokenWithRetries(int generation, String? expectedUid)`

### `_refreshIdTokenOnce(int generation, String expectedUid)`

### `expireSession(AuthSessionExpiredEvent event)`

### `_runSessionExpiration(String? ownerUid, int generation, Object owner)`

### `runAccountMutation(()`

### `_authenticateThothUsb(String provider)`

### `authenticateWithProvider(String provider)`

### `_signInWithOAuthCredentials(Map<String, dynamic> oauthCredentials)`

### `restoreOnboardingState()`

Restore onboarding state from server. Call this on app startup when using cached credentials.

### `_restoreOnboardingState()`

### `SharedPreferencesUtil().foundOmiSource == localSourceAtStart)`

### `updateGivenName(String fullName)`

### `_generateState()`

### `_generateCodeVerifier([int length = _pkceCodeVerifierLength])`

### `_codeChallengeForVerifier(String verifier)`

### `_captureLinkOwner(User user)`

### `_requireLinkOwner(AuthSessionSnapshot owner)`

### `linkWithProvider(String provider)`

### `_authorizeProviderLink(String provider)`

### `_createFirebaseCredential(Map<String, dynamic> oauthCredentials)`

### `linkWithGoogle()`

### `linkWithApple()`
