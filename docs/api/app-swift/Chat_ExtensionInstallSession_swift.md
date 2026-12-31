# `ExtensionInstallSession.swift`

<small>`Chat/ExtensionInstallSession.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ExtensionInstallSession.swift)</small>

## class `ExtensionInstallSession : ObservableObject`

### `install(_ entry: ExtensionCatalog.Entry, secrets: [String: String])`

Repeated presses cannot create suffixed duplicates. A successful receipt
is installation authority; reloading a derived list never installs again.

### `close()`

Dismissal abandons work and publication, not committed user configuration.
Cancel, Escape, and disappearance can all arrive for the same close.

## enum `Phase : Equatable`
