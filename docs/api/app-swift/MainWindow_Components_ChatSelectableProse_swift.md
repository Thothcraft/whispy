# `ChatSelectableProse.swift`

<small>`MainWindow/Components/ChatSelectableProse.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatSelectableProse.swift)</small>

## enum `ChatSelectableProse`

**Selection where the words already are.**

The transcript used to answer "let me copy that date out of your answer"
with a popover: `ChatSelectableTextPopover` re-printed the message, in raw
Markdown, in a floating box beside the row the reader was already looking
at. It was the only remedy available, because SwiftUI's own selection is
permanently barred here — PR #10834 put SwiftUI's own native selection back
on settled rows and reopened FC-selection-overlay-layout-loop in Omi Beta
0.12.146, with every sampled main-thread stack in `SelectionOverlay`,
`setFont` and AttributeGraph while memory climbed without bound.

That boundary is about `SelectionOverlay`, not about selection. An
`NSTextView` *is* its own selection: one view owns one selection, a parent
rebuild replaces a string instead of installing a second overlay, and
nothing per-`Text` is mounted at all. `ChatSelectableTextPopover` already
said so in its own header — it just kept that view outside the transcript.
This brings it inside, so a reader drags across the answer in place, on
their own turns as much as Omi's, and `⌘C` copies exactly what they
highlighted.

`.github/scripts/check_chat_selection_boundary.py` still forbids SwiftUI
selection in the live transcript, and now also forbids it here.

## struct `ChatSelectableProseText : NSViewRepresentable`

One `NSTextView`, laid out by SwiftUI, drawing one run of chat prose.

Deliberately *not* `NSTextView.scrollableTextView()`: an inner scroller
would swallow the transcript's own trackpad gestures the way a fenced code
block does. This view has no scroller, reports the height its text needs at
the proposed width, and lets the transcript do the scrolling.

### `makeCoordinator()`

### `makeNSView(context: Context)`

### `updateNSView(_ textView: NSTextView, context: Context)`

### `sizeThatFits(_ proposal: ProposedViewSize, nsView: NSTextView, context: Context)`

Height for the width the transcript proposed, measured **beside** the
live view rather than inside it.

Measuring in the view's own text container is what broke the column: the
container was left holding a measurement width, the frame later arrived at
a different one, and the answer wrapped to neither. A throwaway layout
manager answers the question without touching what is on screen, and the
live container simply tracks the frame it is finally given.

## struct `CitationHover : Equatable`

## class `Coordinator : NSObject, NSTextViewDelegate`

### `textView(_ textView: NSTextView, clickedOnLink link: Any, at charIndex: Int)`

## class `ChatProseTextView : NSTextView`

A text view that reads as prose rather than as a control.

Two AppKit defaults are wrong for a transcript: the field editor's I-beam
tracking rectangle is fine, but the view would otherwise accept first
responder from a `Tab` walk and steal the composer's focus ring, and a
right-click would open AppKit's editing menu instead of the row's own
"Copy Message" menu.

## struct `ChatSelectableProseBlock : View`

One run of chat prose, selectable, with the citation preview the chip used
to own.

The chip was a `Button` inside a flow layout, which is precisely what made
the surrounding words unselectable: a line of prose had to be chopped into
per-segment `Text` views to make room for it. Here the marker is a link
range inside the one text view, so the same `[7]` is draggable, copyable,
clickable *and* still opens its source on hover.
