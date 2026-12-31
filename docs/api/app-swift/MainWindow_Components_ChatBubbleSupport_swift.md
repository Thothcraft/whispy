# `ChatBubbleSupport.swift`

<small>`MainWindow/Components/ChatBubbleSupport.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatBubbleSupport.swift)</small>

## enum `ChatBubbleTruncation`

Pure collapsed-body policy so the transcript's truncation contract can be
covered without requiring a running SwiftUI window.

The budget is measured in viewports of rendered text, not characters. Five
hundred characters was five lines: every real answer collapsed, and the
reader clicked "Show more" under nearly everything they asked. A reply may
now fill `viewportHeightsBeforeCollapse` screens before the transcript
offers to fold it, and a reply that long starts folded — restored history
should not be mostly one old answer.

## struct `Budget : Equatable`

What the collapsed body may hold, derived from the transcript's geometry.

## extension `EnvironmentValues`

## enum `ChatAssistantAnswerText`

Assistant `text_delta` before the first tool call is commentary, not the answer.
The host still concatenates every delta into `message.text`; this projection is
what the bubble, copy affordance, and truncation must use instead.

### `texts(in slice: ArraySlice<ChatContentBlock>)`

### `fallbackText()`

### `anyText(in slice: ArraySlice<ChatContentBlock>)`

### `fallbackHasText()`

## enum `ChatStructuredFallbackText`

The unaware-client projection of a turn's structured blocks.

A turn that answers with cards writes no prose, so the runtime synthesizes
one line per block — "Goal - Make Omi Great Again", the bare word "Task"
once per task card — and puts it on the message's ordinary text field. That
is the degradation contract for clients that cannot draw the cards
(`agent/src/runtime/content-block-fallback.ts`). A client that *does* draw
them must recognize its own projection and not print it back underneath the
controls it just rendered. Mobile recognizes it the same way, in
`ServerMessage.textIsStructuredFallback`; the two must agree, so this
mirrors the producer case for case.

## struct `ChatMessageTimestamp : View`

Shared understated date treatment for a transcript row and its prompt-rail
preview. Keeping this outside the bubble makes the time contextual rather
than part of the message itself.

## enum `ChatMessageTimestampFormat`

The time a row arrived, at the length it is actually read at.

`Aug 6, 2026 at 1:28 PM` under every reply is a date stamp on a chat message:
six words of chrome for a fact wanted to the minute. Parked at the far end of
the row from the controls it shares a line with, it stopped reading as part of
the message and started reading as page furniture. Today says the time; this
year adds the day; only another year is worth naming.

### `render(_ style: Date.FormatStyle)`

## enum `ChatRowPresentation : Equatable`

What a transcript row *is*, decided once from the message instead of
re-derived by whichever modifier happens to be reading `sender`.

Three cases because the surface has three jobs: words you typed, an answer to
them, and something omi said with nothing in front of it. The first two are a
conversation. The third has to account for its own presence.

## enum `ChatMessageBlockGeometry`

**The message body's ground, decided as arithmetic before it is drawn.**

The fill, the corner that rounds it and the padding that holds text away from that corner are one
decision, and this is the only place that makes it. Splitting them is what broke the transcript:
the spacing rebuild correctly took the capsule's padding off the assistant's reply — an unfilled
reply is not a container and must not be indented like one — and left the capsule's *clip* behind.

A rounded clip is not a decoration on the corners; it is a curve that withdraws from the leading
edge for the whole first `radius` points of the box. At `PageGlass.cardRadius` on a three-line
reply that is 9 pt of withdrawal where the first line's cap height sits, tapering to nothing by its
baseline. With no padding to absorb it, every reply lost the top-left of its opening glyph and the
bottom-left of its closing line's — `I` became a low stub, `l` a high one — while the lines in
between, at the box's full width, were untouched. That taper is the signature: a defect that reads
as "the first character is missing" but only on a block's first and last line.

## extension `View`

### `chatMessageBlock(filled: Bool)`

The message body's ground. See `ChatMessageBlockGeometry` for why the fill is a background shape
rather than a clip: a block only ever rounds what it painted, never the text handed to it.

## struct `ChatProactivePushRow : View`

A proactive push, drawn as the thing it is rather than as a reply.

Nothing above it explains why it is there, so it says so itself: a bell on the
leading edge and a quiet fill that lifts it off the panel. Left bare it
rendered as a one-line string dropped into the middle of a conversation —
visually identical to an answer, but to a question nobody asked. The fill is
not a contradiction of the bare-assistant rule above: a reply is unfilled
*because* the question above it is its context, and this row has none.

## struct `ProactiveNotificationBadge : Equatable`

## struct `BackgroundAgentSummary : Equatable`

## enum `ChatBubbleMetadataBand : Equatable`

Footer actions for an assistant row. A finished reply is rateable as soon as
it has copyable text; waiting for `isSynced` hid thumbs on the live tail
because completion clears streaming before the journal remote id lands.
Persistence of that rating is `ChatMessageRatingPersistence` — show the
buttons now, PATCH after sync.

## enum `ChatBubbleIdentity`

Visible identity for `ChatBubble`'s Equatable skip. Sync, metadata, and
structured blocks change the footer and tool rail without changing `text`.

## struct `SuggestedTaskChatCard : Equatable`

A task Omi proposed while listening, rendered in chat as a card the reader can
act on. INVARIANT I1: the proposal is a pending Candidate — it is not in the
task list, and "Add to Tasks" is the gesture that puts it there. This replaces
the old "✓ Saved to Tasks" receipt, which announced a write the user never asked
for.

Carried through the transcript inside the message text, the same way
`BackgroundAgentSummary` is, so it survives a reload with no schema change:
`[Suggested task id=<candidateID>] <description>`

## struct `ChatSuggestedTaskRow : View`

Chat presentation of a suggested task. Mirrors `ChatProactivePushRow`'s chrome so
the two read as one family, and adds the single action that matters.

## enum `ChatTurnFailurePresentation : Equatable`

**How a turn that stopped mid-sentence tells the reader it was cut off.**

A voice barge-in persists whatever the assistant had said so far with a
terminal `.failed` status. Before this, a truncated answer rendered exactly
like a complete one — "…arrive on Saturday," with nothing to say it was
interrupted — because the only failure affordance was a stamp for a row
with no text at all.
