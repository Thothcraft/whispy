# `AppsCatalogKind.swift`

<small>`MainWindow/Pages/AppsCatalogKind.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/AppsCatalogKind.swift)</small>

## enum `AppsCatalogKind : String, CaseIterable, Identifiable`

The Apps surface contains three different catalog kinds. Keeping the kind
explicit prevents marketplace filters from looking like they also refine
local imports and memory exports.

### `searchResultCount(apps: Int, imports: Int, exports: Int)`
