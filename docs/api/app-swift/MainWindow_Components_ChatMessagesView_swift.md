# `ChatMessagesView.swift`

<small>`MainWindow/Components/ChatMessagesView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatMessagesView.swift)</small>

## struct `LocalSendToken : Equatable`

A token that callers pass when the local user sends a message.
This allows ChatMessagesView to distinguish genuine user sends from
messages arriving via polling, sync, or other sources — without
inferring solely from messages.count changes.

## enum `ChatMessageDeduplicator`

Pure duplicate-detection for the chat transcript. Extracted so it is unit
testable and so the fingerprint can't silently collide distinct messages.

## struct `ChatTranscriptDuplicateKey : Equatable`

**When duplicate detection has to run again.**

It is a full pass over every long message in the mounted window — 4.2 ms at
the 500-row cap, measured — and the transcript used to re-derive it on every
body evaluation, which during a streamed answer is once per 35 ms flush. A
streamed tail cannot create a duplicate *pair* among the rows above it, so
the derivation belongs to the transcript's **shape** rather than its content:
which rows are present, how many are mounted, whose conversation it is, and
the moment a turn settles and its text stops being rewritten.

## enum `ChatConversationIdentity`

Stable conversation identity sentinels for surfaces without a persisted session.

## enum `ChatConversationSwitch`

Pure decision for the conversation-switch scroll-state reset. Callers pass
the stable conversation/session identity; message IDs are not identities
because prepending history changes the first message in the same chat.

## enum `ChatInitialRestoreState : Equatable`

Lifecycle state for the one-shot launch placement. A pending placement may
be retried if SwiftUI removes the chat surface during Home's launch
transition; explicit reader input permanently wins for this view lifetime.

## enum `ChatTranscriptLayout`

**The rhythm of the transcript**, which is what makes a column of short
messages read as a conversation instead of as scattered text.

One rule: things that belong together sit closer than things that do not. A
reply belongs to the question above it, so that gap is the small one; the next
question starts a new exchange, so that gap is the large one. Before this the
stack used a single 16 pt gap everywhere, which said nothing about what went
with what — and because each row also carried a permanently reserved metadata
band and a container's padding without a container, consecutive one-line
messages ended up roughly 140 pt apart.

## enum `ChatScrollJumpPlacement`

**Where the jump-to-latest control sits: in the transcript's own trailing gutter, never on a
message.**

It floats over a live transcript, so "in the corner" is not a placement. A 36 pt disc inset 16 pt
reached 52 pt in from the scroll view's trailing edge while the message column stops at the
transcript's trailing inset — 32 on the ask panel — so the control sat *on* the trailing edge of
every user bubble it passed, which is the one place a right-aligned transcript guarantees there is
something to cover.

The transcript already keeps a clear gutter on that side (it is the trailing half of the same
symmetric inset whose leading half holds the assistant's mark). So the control is fitted to that
gutter rather than dropped on top of it: as large as the gutter allows, pushed to the outside of
it, and clamped so it stays a real click target on hosts whose gutter is too small to hold one.

## enum `ChatTranscriptWindow`

The desktop transcript is deliberately a recent-window view. Older turns
stay in the canonical journal, but rendering an unbounded timeline makes
ordinary chat sessions progressively more expensive to scroll and update.

## enum `Presentation : Equatable`

## struct `Policy : Equatable`

Controls how many locally available rows are mounted before the reader
explicitly asks for older context. The expanded limit stays bounded so
the eager stack retains stable rich-Markdown geometry.

## enum `EarlierAction : Equatable`

## struct `ChatMessagesView <WelcomeContent: View>: View`

Reusable chat messages scroll view extracted from ChatPage.
Used by both ChatPage (main chat) and TaskChatPanel (task sidebar chat).
