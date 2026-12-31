# `ChatScrollBehavior.swift`

<small>`MainWindow/Components/ChatScrollBehavior.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatScrollBehavior.swift)</small>

## extension `Notification .Name`

## enum `ChatScrollLiveEdge`

The narrow distance from the live edge that means the reader has actually
returned to it. A generous threshold makes a deliberate small upward scroll
look like "follow the stream" and pulls the reader back down on the next token.

## enum `FollowResumeSource : Equatable`

## enum `ChatInitialRestoreSettle`

**The initial restore's settling passes, as a stability-seeking policy.**

A saved conversation must open at its live edge, and rich rows (Markdown
blocks, code, remote images) can expand across several SwiftUI layout turns
after the first placement, so the restore re-pins the live edge a few more
times before it declares itself settled. A fixed ladder long enough to cover
the slowest reflow made every switch pay the whole ladder even when the
document had already stopped changing after the first pass — the reader
watched a settled transcript keep "settling" for a full second.

A tighter ladder plus a stability check: a pass that measures the same
document height as the pass before it has nothing left to re-pin, so the
restore completes there and the remaining passes are cancelled. The ladder's
last pass still completes unconditionally, so a document that never holds
still for two consecutive passes reaches `.completed` exactly as before.

## enum `ChatScrollFollowThrottle`

**How often a following transcript re-reaches the live edge while an answer
streams.** A rate limiter, not a quiet period.

The previous implementation cancelled its pending scroll on every content
change and rescheduled it 80 ms out. That is a trailing debounce wearing a
throttle's name, and it has one behaviour that matters here: while the input
keeps arriving faster than the window, the scroll never runs at all.
`ChatProvider` flushes streamed text every 35 ms
(`ChatStreamingBuffer(flushInterval: 0.035)`), which is exactly that case —
so a following reader was abandoned for the entire answer and then snapped
back the instant the stream stopped. Measured on the mounted transcript, the
live edge ran 387 pt past a 600 pt viewport and never once caught up.

A throttle instead: the first request runs immediately, and any request
inside the window queues **one** run at the window's end without pushing that
deadline back. Continuous streaming therefore follows at a steady ~12 Hz.

## enum `Decision : Equatable`

## class `ChatFollowGlide`

### `glide(clipView: NSClipView, to target: NSPoint, duration: TimeInterval)`

### `cancel()`

Reader input and teardown call this; an in-flight glide must never fight
the viewport's owner.

## class `ChatLiveEdgePinner`

### `start(track: @escaping () -> Void)`

Begin (or keep) pinning. An already-armed pinner keeps its cadence and
only refreshes the tracking closure — restarting the timer on every flush
would reset the tick phase 28 times a second.

### `cancel()`

Reader input, stream end, and teardown call this; a pinner must never
fight the viewport's owner.

## class `ChatProgrammaticScrollSignal : @unchecked Sendable`

The moments the transcript moved its own viewport.

`UserScrollDetector` promotes an open mouse press to reader ownership as
soon as the clip view moves, because a scrollbar-track click repositions the
viewport without ever emitting a drag. That test could not tell the app's
own follow-scroll apart from the reader's: while an answer streams the
transcript re-reaches the live edge every
`ChatScrollFollowThrottle.interval`, so a press still open when one of those
lands reads as "the reader took the viewport" and ends follow mode for the
rest of the answer. Now that every content block is something you can click,
a press inside a streaming transcript is ordinary.

Read and written only on the main thread, like every other participant in
the transcript's scroll handling.

### `markProgrammaticScroll(at now: TimeInterval = ProcessInfo.processInfo.systemUptime)`

Call immediately *before* moving the viewport, so the bounds change AppKit
posts afterwards falls inside the grace window.

## enum `ChatPressPromotionPolicy`

Whether viewport movement observed during a press belongs to the reader.

## enum `Movement : Equatable`

## struct `UserScrollDetector : NSViewRepresentable`

Detects user scroll-wheel / trackpad gestures, mouse interactions, and
keyboard scroll-navigation on the enclosing NSScrollView.

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: NSView, context: Context)`

### `makeCoordinator()`

## class `Coordinator : NSObject, @unchecked Sendable`

### `scheduleAttachment(for view: NSView)`

### `install(for view: NSView)`

### `stop()`

## enum `ChatScrollMode : Equatable`

Explicit scroll intent model for streaming follow behavior.

## enum `ChatArrivalScrollPolicy`

Deterministic arrival policy shared by the main transcript's live edge.
A prompt materialized while opening Chat should be visible; the same prompt
arriving while the user reads history must leave their position untouched
and surface the existing jump-to-latest affordance instead.

## enum `Action : Equatable`

## enum `ChatTranscriptPrependPreservation`

Keeps the same rows on screen after older messages are inserted above the
viewport — "Show older messages" / "Load earlier messages".

Inserting at the top of an NSScrollView leaves the clip origin at zero, which
is the newly loaded oldest row. Restore by the document-height delta, not by
hoping `scrollTo` wins a race with the click that triggered the load.

## struct `Snapshot : Equatable`

## struct `ChatScrollContainer <Content: View>: View`

First-class chat scroll container used by floating/notch transcripts.
It follows streaming content only while the reader is at the live edge.
