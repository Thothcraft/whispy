# `PointingHandOnHover.swift`

<small>`MainWindow/Components/PointingHandOnHover.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/PointingHandOnHover.swift)</small>

## struct `PointingHandOnHover : ViewModifier`

The pointing hand while a clickable element is hovered, pushed
and popped in balance. SwiftUI does not deliver `onHover(false)` when a
hovered view leaves the hierarchy — a transcript refresh or re-sync rebuilds
every bubble — so an unpaired push would leave the hand over the whole app;
`onDisappear` is the exit that hover never reports.

Shared: every clickable surface that is not a system control uses `.pointingHandOnHover()` rather
than pushing `NSCursor` itself.

### `body(content: Content)`

## extension `View`

### `pointingHandOnHover(_ onHoverChange: ((Bool) -> Void)? = nil)`

The pointing hand over a clickable surface, balanced even when the view disappears mid-hover.
