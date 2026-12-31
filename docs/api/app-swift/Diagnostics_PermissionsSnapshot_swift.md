# `PermissionsSnapshot.swift`

<small>`Diagnostics/PermissionsSnapshot.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Diagnostics/PermissionsSnapshot.swift)</small>

## enum `PermissionsSnapshot`

Every permission row the Permissions page shows, as flat values a harness can assert on.

It lives outside `DesktopAutomationBridge` because that file is line-count ratcheted against
`main`, and because a snapshot of permission state is a thing worth reading on its own rather
than a closure buried in a registration table.

`missing` comes straight from `AppState.missingPermissions`, which is the point: a permission
the app can report missing and the page cannot show is a divergence this makes visible to a
test rather than only to someone scrolling the pane.
