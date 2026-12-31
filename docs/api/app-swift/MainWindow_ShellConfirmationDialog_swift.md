# `ShellConfirmationDialog.swift`

<small>`MainWindow/ShellConfirmationDialog.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ShellConfirmationDialog.swift)</small>

## struct `ShellConfirmationDialog : View`

A confirmation card over a bounded dim: a title, a sentence, the verb, and the way out.

Presented with `View.shellConfirmation(...)` rather than constructed directly, so the presented
state and the accessibility gate on the content behind it stay in one place.

## extension `View`
