# `ConversationSummarySections.swift`

<small>`MainWindow/Components/ConversationSummarySections.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ConversationSummarySections.swift)</small>

## struct `ConversationSummaryBody : View`

The one summary body mounted by conversation detail.

Keeping the selection branch here makes the no-duplicate invariant testable against the actual
production composition. The parent detail view owns the surrounding header/actions and only
supplies the transcript navigation callback.

## struct `ConversationSummaryAttributionBadge : View`

Where this particular summary was produced.

Per conversation, never per tier: free mobile conversations are summarized in
the cloud today (`free_tier_processing_policy` returns `process_normally` for
every non-desktop source), so a tier-wide "processed on your device" claim on
this surface would be false for the same account on another platform.

## struct `ConversationSummaryEmptyStateView : View`

Shown instead of an empty summary body.

The transcript is mentioned in every message because it is the thing the
reader still has, and on this surface it is immediately below.

## struct `ConversationSummarySections : View`

The conversation's headed summary blocks, in backend order.

This is used only when `ConversationSummarySelection` has selected the sections projection, so
it must never be mounted in addition to the selected overview/app body. Source ids are filtered
against the loaded transcript before the sources control is shown; stale or unknown ids remain hidden.
