# `NavigationControls.swift`

<small>`MainWindow/Components/NavigationControls.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/NavigationControls.swift)</small>

## struct `BackChip : View`

The drill-in way out: a glass chip on the leading edge naming where it goes.

A bare "Back" is allowed only when the destination genuinely has no name the reader would
recognise; prefer the destination ("Conversations", "Summary", "Rewind").

## struct `DismissButton : View`

The overlay way out: an xmark on the trailing edge.

A real `Button` (not a tap gesture) so accessibility exposes it as a labeled "Close" control and
keyboard users can reach it.

## enum `Size`

## struct `SafeDismissButton : View`

A dismiss button for `DismissAction`-driven sheets that prevents click-through to underlying
views on macOS. Uses a tap gesture with an async delay so the click is fully consumed before the
sheet tears down. Looks exactly like `DismissButton`.

## struct `ClearFieldButton : View`

The clear control inside a search or text field: a filled circle-x at the field's trailing edge.
It clears the field; it never closes anything, which is why it is not a `DismissButton`.
