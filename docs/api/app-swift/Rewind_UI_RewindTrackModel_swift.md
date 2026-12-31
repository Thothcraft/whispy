# `RewindTrackModel.swift`

<small>`Rewind/UI/RewindTrackModel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/RewindTrackModel.swift)</small>

## struct `RewindActivityBlock : Equatable`

A contiguous stretch of one app on the timeline.

The unit the track draws, and deliberately not "one screenshot". A day of capture is thousands of
rows and a few dozen stretches; drawing a rectangle per row is what made the old strip a barcode
with no legible app identity in it, and it is also what made every redraw a thousand-fill loop.

## enum `RewindTimelineNavigation`

Pure navigation policy shared by the AppKit track and the SwiftUI page.

## enum `RewindTrackWindow`

The time window the track is showing, and how it is derived from the loaded capture history.

Split out of the view because it is the whole of the track's arithmetic and none of its drawing:
a pure function of timestamps that a hermetic test can drive without a window server.

## enum `RewindTimelinePresentation`
