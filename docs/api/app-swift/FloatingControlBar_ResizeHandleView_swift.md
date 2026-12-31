# `ResizeHandleView.swift`

<small>`FloatingControlBar/ResizeHandleView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/ResizeHandleView.swift)</small>

## struct `ResizeHandleView : NSViewRepresentable`

NSViewRepresentable that adds a bottom-right corner resize handle.
Always active — not gated by the draggableBarEnabled toggle.

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: ResizeHandleNSView, context: Context)`

## class `ResizeHandleNSView : NSView`

## struct `ResizeGripShape : View`

Three staggered diagonal dots — standard macOS resize-grip indicator.
