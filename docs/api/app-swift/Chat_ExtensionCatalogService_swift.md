# `ExtensionCatalogService.swift`

<small>`Chat/ExtensionCatalogService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ExtensionCatalogService.swift)</small>

## enum `ExtensionCatalogService`

Fetches marketplace catalogs and installs what the user picks into `~/.omi`.

Every browse path is fail-open: a failure records a fallback and yields no entries, so the
Marketplace section empties while the installed lists keep working offline. Installs are the
opposite — they report their error, because a silent no-op after pressing Install is a lie.

## enum `CatalogError : LocalizedError`

## enum `InstallReceipt : Equatable, Sendable`

The persisted identity, rather than the catalog title: a configured server with that name
may already exist, so setup must continue against the collision-resolved entry just added.
This receipt carries no credentials and does not claim that a server is authenticated.
