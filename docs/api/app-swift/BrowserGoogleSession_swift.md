# `BrowserGoogleSession.swift`

<small>`BrowserGoogleSession.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/BrowserGoogleSession.swift)</small>

## struct `BrowserGoogleSession : Equatable`

## class `BrowserKeychainCache : @unchecked Sendable`

Browser Safe Storage strategy for Chromium cookie scraping.

Production-family bundles only: developer builds return nil without calling
SecItem (login-keychain prompts are production-only).

Primary path: read the browser-created generic-password item in-process via
`SecItemCopyMatching`. macOS attributes the keychain prompt to the *requesting
process*, so the in-process read shows "<this app> wants to access …" — the app
identity the user must recognize before granting — instead of "security wants to
access …" (which is what shelling out to `/usr/bin/security` produced).

An explicit user-requested read may require approval. For a stably signed app,
choosing "Always Allow" lets macOS add this app's code-signing identity and
partition ID to the item's ACL, so later reads can proceed without another prompt.
Background probes use a non-interactive authentication context and fail closed;
they never turn a missing grant into a password sheet. We intentionally do not
retry through `/usr/bin/security`: that would attribute any second prompt to the
CLI and persist access for the wrong requester.

The in-memory cache below coalesces concurrent explicit reads within a single app
run; passive callers cannot consume either a cached secret or the Keychain item.
We do not duplicate browser Safe Storage secrets into app preferences.

### `beginUserInitiatedOperation()`

Start a new explicit connector operation. A denied Safe Storage read is
sticky for the operation so scanning several browser profiles cannot
produce one password sheet per profile, but a later user action may try
again once.

### `password(for service: String, account: String, userInitiated: Bool = false)`

### `invalidate(cacheKey: String)`

## struct `BrowserPythonRunner`

## enum `BrowserPythonRunnerError : LocalizedError`
