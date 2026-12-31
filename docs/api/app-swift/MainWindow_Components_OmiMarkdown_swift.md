# `OmiMarkdown.swift`

<small>`MainWindow/Components/OmiMarkdown.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/OmiMarkdown.swift)</small>

## struct `OmiMarkdown : View`

Omi's stable Markdown renderer for chat and other live-updating text surfaces.

Parses content once into text, code, and table blocks:
- Text segments render as a single `Text(AttributedString)`.
- Code blocks render with proper monospace font and background box.
- Tables use an Omi-owned `Grid` with fixed decoration. They deliberately
avoid geometry preferences.
- Thematic breaks render as a quiet, branded section divider rather than
leaking their Markdown source (`---`) into a response.

Live chat Markdown deliberately disables native SwiftUI text selection, and
**there is no opt-in** — not per host, not for settled rows. PR #10834 tried
exactly that and reopened FC-selection-overlay-layout-loop in Omi Beta
0.12.146: every sampled main-thread stack sat in `SelectionOverlay`,
`setFont`, intrinsic-size invalidation and AttributeGraph while memory grew
without bound. Settled rows are not safe either — they still participate in
transcript loading, scrolling, window resizing and parent-state updates.
`.github/scripts/check_chat_selection_boundary.py` enforces this.

A reader who needs to drag a date out of an answer no longer opens a popover
beside the row: `appKitProseSelection` draws that prose through
`ChatSelectableProse` instead, where one `NSTextView` owns one selection and
installs no overlay for a rebuild to thrash. That is not an opt-in to the
paragraph above — it is the other half of it, and the boundary check guards
both files. Chat bubbles keep their whole-message copy action, and code
blocks and tables keep their own focused copy controls.

## enum `Style : Equatable`

## struct `OmiMarkdownContent : View, Equatable`

Keeps parent-only UI feedback (copy checkmarks, hover chrome, ratings) from
rebuilding unchanged message content. Combined with the selection-free
render boundary above, this prevents AppKit font invalidations from
re-entering AttributeGraph while the transcript changes. The AppKit prose path joins this island (citations opt out).

## struct `VerticalWheelPassthrough : NSViewRepresentable`

A fenced code block scrolls horizontally, but it lives inside the vertical
transcript scroller. AppKit otherwise lets the inner `NSScrollView` consume
an entire trackpad gesture even when the gesture is vertical, stranding the
transcript at whichever code block happens to pass under the pointer.
Preserve horizontal code navigation while routing vertical intent to the
enclosing transcript.

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: NSView, context: Context)`

### `makeCoordinator()`

## class `Coordinator`

### `scheduleAttachment(for view: NSView)`

### `install(for view: NSView)`

### `handle(_ event: NSEvent)`

### `stop()`

## struct `OmiMarkdownDocument : Equatable`

### `appendBlock(_ kind: Block.Kind)`

### `flushText()`

## struct `Block : Identifiable, Equatable`

## enum `Kind : Equatable`

## enum `OmiMarkdownInlineCode`

Finds simple, closed inline-code spans so the code itself can be an explicit
copy target. Unterminated backticks stay ordinary text while an assistant
response is still streaming.

### `appendText(_ range: Range<AttributedString.Index>)`

## enum `Segment : Equatable`

## struct `Placeholder : Equatable`

## struct `MaskedMarkdown : Equatable`

## enum `RenderSegment`

## extension `OmiMarkdownInlineCode`

## enum `OmiMarkdownTilde`

Tilde runs, held to the GFM rule.

GFM strikethrough is `~~text~~`. Foundation's Markdown parser also honours a *single* `~` as a
delimiter, which GFM does not — and a lone tilde is overwhelmingly ordinary text: an approximate
price, an approximate duration, a home directory.

The reported answer was a list of ticket prices. `(~$190)` and `(~$230)` are each flanked by
punctuation on both sides, so each tilde can both open and close a run: they paired with *each
other*, struck out the whole sentence between them, and swallowed their own tildes on the way, so
the prices lost the very character that made them approximate.

Escaping every tilde run that is not exactly two restores the GFM rule at the delimiter level,
which is the level the defect lives at — the content is never rewritten. `~~struck~~` still
strikes. A run of three or more was already literal in the underlying parser and stays that way.

## struct `OmiMarkdownInlineFlowLayout : Layout`

### `sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout Void)`

### `placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout Void)`

## enum `ChatCitationMask`

### `appendText(_ range: Range<AttributedString.Index>)`

### `appendWords(_ range: Range<AttributedString.Index>)`

## struct `Marker`

## struct `Masked`

## struct `InteractiveMask`

## enum `Unit`

## enum `PlaceholderUnit`

## struct `ChatCitationPreview : View`

## extension `String`

## struct `OmiMarkdownTable : Equatable`

## enum `ColumnAlignment : Equatable`
