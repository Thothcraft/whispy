# `PermissionsPageChrome.swift`

<small>`MainWindow/Pages/PermissionsPageChrome.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/PermissionsPageChrome.swift)</small>

## enum `PermissionNavSymbol`

The nav glyph for Permissions. A lock, not a warning: the page can still shout when a grant
is missing, but the row that opens it is just another settings destination.

## enum `PermissionsPageChrome`

Presentation policy for the Permissions settings page.

Granted rows are a compact status list, not empty disclosures. The success banner is the
settled-state signal; the page title itself stays "Permissions" in both states.
