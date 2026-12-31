# `NotchGlassChrome.swift`

<small>`FloatingControlBar/NotchGlassChrome.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/NotchGlassChrome.swift)</small>

## enum `NotchGlass`

The pill's glass, as values rather than as statements inside a view.

Every decision is a pure function of at most one `Bool`, for the same reason `InkGlass` reduced
the surface itself that way: it puts "the pill really is black in both themes" and "Reduce
Transparency really produces an opaque pill" inside reach of a hermetic test, and leaves the views
with no chrome judgement of their own.

## struct `NotchGlassBackdrop : NSViewRepresentable`

The pill's blurred backdrop: `InkGlass`'s material, pinned dark.

The ported `NSVisualEffectView` path and never SwiftUI's `Material`, which is *within-window*
vibrancy — it would blur the app's own content instead of the desktop, and over a borderless
transparent panel there is no app content to blur, so the surface would come out empty.

### `makeNSView(context: Context)`

### `updateNSView(_ view: NSVisualEffectView, context: Context)`

## extension `View`
