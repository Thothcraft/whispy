# `WhatsNewToast.swift`

<small>`WhatsNewToast.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/WhatsNewToast.swift)</small>

## class `WhatsNewToast : ObservableObject`

### `presentIfUpdated()`

Show the card once when the running build is newer than the last one we
announced. Records a baseline silently on the first tracked launch so we
never show it on a fresh install — only after a real update.

### `present(version: String)`

### `dismiss()`

## struct `WhatsNewToastOverlay : View`

Bottom-right corner overlay for the main window. Attach with
`.overlay(alignment: .bottomTrailing) { WhatsNewToastOverlay() }`.
