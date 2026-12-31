# `ChatScrollPositionDetector.swift`

<small>`MainWindow/Components/ChatScrollPositionDetector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatScrollPositionDetector.swift)</small>

## struct `ChatScrollPosition : Equatable`

An AppKit-owned snapshot of the transcript viewport. Sending this through
the scroll detector keeps scroll/layout measurement out of the SwiftUI
message stack, which otherwise risks an AttributeGraph feedback loop.

## struct `ScrollPositionDetector : NSViewRepresentable`

Detects scroll position changes by observing the underlying NSScrollView.

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: NSView, context: Context)`

### `makeCoordinator()`

## class `Coordinator : NSObject, @unchecked Sendable`

### `scheduleAttachment(for view: NSView)`

### `setupScrollObserver(for view: NSView)`

### `stop()`

### `checkScrollPosition()`
