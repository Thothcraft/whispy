# `RewindTrack.swift`

<small>`Rewind/UI/RewindTrack.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/RewindTrack.swift)</small>

## class `RewindTrackNSView : NSView`

### `nearestIndex(to instant: Double)`

The capture nearest an instant, by binary search.

The strip this replaces scanned every frame position on every mouse event to find the closest
one; at a day of capture that is a linear pass per pointer sample.

### `handleMagnification(_ delta: Double, phase: NSEvent.Phase, atX x: CGFloat)`

The pinch state machine, split from `magnify(with:)` because an `NSEvent` of a gesture type
cannot be constructed outside the window server — so this is the seam a test can drive, and it
is the production path from the first line after the event is unpacked.

## Functions

### `update(_ text: NSAttributedString)`
