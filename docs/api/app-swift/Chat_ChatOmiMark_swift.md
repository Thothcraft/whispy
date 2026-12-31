# `ChatOmiMark.swift`

<small>`Chat/ChatOmiMark.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatOmiMark.swift)</small>

## enum `ChatMarkMotion : Equatable`

## enum `ChatOmiMarkPlacement`

## struct `ChatOmiMark : View`

## enum `Anchor`

## enum `FrameSchedule : Equatable`

## struct `ChatOmiMarkAnimatedFrames : NSViewRepresentable`

The animated mark as an AppKit view that repaints itself on its own timer.

### `makeNSView(context: Context)`

### `updateNSView(_ view: ChatOmiMarkFrameView, context: Context)`

## class `ChatOmiMarkFrameView : NSView`

### `configure(model: ChatMarkModel, motion: ChatMarkMotion, base: CGFloat, anchor: ChatOmiMark.Anchor)`

### `stop()`

## struct `ChatMarkModelSnapshot : Equatable`

## class `ChatMarkModel`

### `advance(to date: Date, motion requested: ChatMarkMotion?, reduceMotion: Bool)`

### `draw(in context: CGContext, size: CGSize, base: CGFloat, anchor: ChatOmiMark.Anchor)`

The same frame, drawn with Core Graphics for the AppKit-hosted animation.
The fill is resolved through the glass's pinned appearance, not the
window's: on a dark-Aqua window the transcript panel is still light, and
a dynamic `labelColor` would resolve near-white there — dots on glass,
invisible. The resting `Ink.primary` Canvas reads the pinned scheme
through the environment; this is its AppKit twin.

## struct `DotPlacement : Equatable`

One dot's place and opacity for the current frame.
