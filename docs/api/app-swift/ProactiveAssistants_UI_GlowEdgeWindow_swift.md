# `GlowEdgeWindow.swift`

<small>`ProactiveAssistants/UI/GlowEdgeWindow.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/UI/GlowEdgeWindow.swift)</small>

## enum `GlowEdge`

Which edge of the target window this glow window represents

## class `GlowEdgeWindow : NSWindow`

A transparent, click-through window that displays glow on one edge of a target window.
By using 4 separate edge windows positioned AROUND (not on top of) the target window,
we avoid blocking hover events in the target window's content area.

### `calculateFrame(for targetRect: NSRect)`

Calculate the frame for this edge window based on the target window's bounds

### `updateFrame(for targetRect: NSRect)`

Update the window frame to position around the target window

## struct `GlowEdgeView : View`

A SwiftUI view that displays an animated glow effect for a single edge
Uses the same MeshGradient animation as the original GlowBorderView
