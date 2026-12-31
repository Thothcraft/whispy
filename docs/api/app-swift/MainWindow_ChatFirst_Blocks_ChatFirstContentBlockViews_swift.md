# `ChatFirstContentBlockViews.swift`

<small>`MainWindow/ChatFirst/Blocks/ChatFirstContentBlockViews.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/Blocks/ChatFirstContentBlockViews.swift)</small>

## enum `ChatFirstQuestionCardOptionsPolicy : Equatable`

Choices are controls only while the kernel-backed parent is the completed
tail of Main Chat. The runtime remains authoritative at selection time;
this view's gate simply avoids presenting obsolete choices as actionable.
Whether a question card's options are pressable, dimmed, or gone.

Three different situations used to collapse into one boolean, and the losing
two both rendered as "no options at all": a question already answered (right),
a question whose turn is no longer the tail (right), and a question on an
account whose capability has not resolved (wrong — that reader saw a question
with no visible answers and no explanation).

## struct `QuestionCardView : View`

## struct `TaskCardView : View`

## enum `ChatFirstTaskCardHydration`

What a finished hydration is allowed to write back to the card.

`.task(id:)` cancels the in-flight hydration when its key changes, but Swift
cancellation is cooperative: the body keeps running and its `await` still
returns. A hydration that started while the card had no task can therefore
land *after* the reader has ticked that task, carrying an answer from before
the tick — and `resolveCanonicalTask` answers nil for any row it cannot
vouch for, including one whose owner lease turned over mid-flight. Applying
that late nil cleared the retained task and marked hydration finished, which
is exactly the pair that renders "Task is no longer available" under a task
the reader had just completed.

Observed directly: a card visibly showing its task logged
`hydrated resolved=nil` from a hydration still in flight behind it.

## enum `Resolution : Equatable`

## enum `ChatFirstTaskCardPresentation`

## enum `ChatFirstTaskCardReconciliation`

Keeps the card's acknowledgement tied to the owner-safe store's reconciled
record. A failed remote mutation leaves the original task in the store, so
the view never converts a tap into a false success signal.

## struct `GoalLinkView : View`

## struct `CaptureLinkView : View`

## struct `ConversationLinkView : View`

## enum `ChatFirstConversationLinkPolicy`

The detail fetch is authoritative for a conversation link. Keep a small
pure policy around the ID check so malformed or mismatched responses take
the same unavailable path as a failed request instead of opening a nearby
paginated row.

## enum `ChatFirstConversationCitationRoute : Equatable`

Where a chat citation for a conversation opens, decided from the record the
server returns for the cited ID.

## extension `ChatFirstConversationLinkPolicy`

## struct `MemoryLinkView : View`

## struct `MemoryReviewCardView : View`

The `memoryReviewCard` block, rendered as the same rows the daily summary card uses.

One row view, two arrival paths. The desktop's live path is the summary record — this app has
no `day_summary` chat row today — but the block is the contract both shells share, and giving it
a second row implementation is how the two surfaces would drift into disagreeing about what a
verdict means.

## struct `ChatFirstDestinationBadge : View`

A compact typed destination control shared by rich Chat cards and the
universal Tasks page. Its closure is intentionally the only navigation
surface: callers supply typed shell focus rather than model text or URLs.

## struct `ChatFirstUnavailableBlockView : View`
