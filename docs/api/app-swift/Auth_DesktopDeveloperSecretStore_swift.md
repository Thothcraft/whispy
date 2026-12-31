# `DesktopDeveloperSecretStore.swift`

<small>`Auth/DesktopDeveloperSecretStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Auth/DesktopDeveloperSecretStore.swift)</small>

## class `DesktopDeveloperSecretStore : @unchecked Sendable`

File-backed secret store for non-production desktop bundles.

Production-family apps keep using the login keychain. Developer bundles (Omi Dev,
named `omi-*` apps, ad-hoc / Apple Development local builds) persist the same
service/account strings in a JSON file so rebuilds never prompt SecurityAgent.

Layout:
`~/Library/Application Support/<DesktopLocalProfile.storageDirectoryName>/developer-secrets/<bundle-id>.json`.
Omi Dev shares the `Omi` Application Support root with stable, so the file is keyed
by bundle id. Keys are `service + NUL + account` (`"\u{0}"`).

### `readString(service: String, account: String)`

### `setString(_ value: String, service: String, account: String)`

### `secretsDirectoryURL()`

### `fileURL()`
