# `DesktopKeychainStore.swift`

<small>`DesktopKeychainStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/DesktopKeychainStore.swift)</small>

## enum `DesktopKeychainStore`

Secret-store facade for desktop credentials.

Shipped bundles (`com.omi.computer-macos` and `com.omi.computer-macos.beta`,
`AppBuild.isProductionBundle`) persist through the login keychain. Every other
bundle (Omi Dev, named `omi-*` apps, ad-hoc / Apple Development local builds)
uses `DesktopDeveloperSecretStore` so rebuilds never call SecItem and never
prompt SecurityAgent.

Login-keychain constraints (production only; see #9167 / keychain ACL prompt fix):
- Never opt into the data-protection keychain (`kSecUseDataProtectionKeychain`) — this
non-sandboxed Developer ID app has no `keychain-access-groups` entitlement.
- Never present the macOS keychain password dialog. Reads/writes that would require UI
fail closed (`nil` / `false`).
- Scope service names by signing Team ID **and** bundle id so:
- Apple Development / named-bundle builds cannot poison notarized Beta/Prod
- Local contributors' Omi Dev / `omi-*` / ad-hoc rebuilds cannot poison each other
(path/signature ACL mismatches between same-team apps)
- Do **not** query the pre-scoping legacy service names from app code. Those items may
carry a foreign-team ACL; even with `LAContext.interactionNotAllowed`, SecItem can
still surface the login-keychain password sheet (`errSecUserCanceled` / -128). Leave
orphans alone — UserDefaults migration covers auth continuity for older installs.

## enum `Backend : Equatable`

## struct `KeychainOperations`

## enum `ReadResult : Equatable`
