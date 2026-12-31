# `OmiToast.swift`

<small>`MainWindow/Components/OmiToast.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/OmiToast.swift)</small>

## struct `UndoToast : View`

The undo toast every deferred delete shows.

## class `OmiToastCenter : ObservableObject`

### `confirm(_ message: String)`

Shows a one-line confirmation for `OmiFeedbackTiming.confirmation`.

### `notice(_ message: String, systemImage: String = "info.circle")`

A one-line notice that is not a success ("Merge failed"), shown for the informational time.

### `copy(_ text: String, confirming message: String = "Copied")`

## struct `Toast : Equatable, Identifiable`

## extension `View`

### `omiToastHost()`

Mount once, at the shell root, so every page's confirmations land in the same place.

## Functions

### `body(content: Content)`
