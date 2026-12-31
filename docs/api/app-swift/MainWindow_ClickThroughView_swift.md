# `ClickThroughView.swift`

<small>`MainWindow/ClickThroughView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ClickThroughView.swift)</small>

## class `ClickThroughHostingView <Content: View>: NSHostingView<Content>`

Custom NSHostingView that accepts first mouse events for click-through behavior.

## struct `ClickThroughView <Content: View>: NSViewRepresentable`

A view wrapper that enables click-through behavior on macOS.
Uses a fixed width to preserve sidebar sizing.

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: ClickThroughHostingView<Content>, context: Context)`

## extension `View`

### `clickThrough(enabled: Bool = true)`

Wraps this view to enable click-through behavior.
The view will maintain its intrinsic size.
