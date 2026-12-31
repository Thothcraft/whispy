# `ConversationDetailRequestIdentity.swift`

<small>`MainWindow/Pages/ConversationDetailRequestIdentity.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/ConversationDetailRequestIdentity.swift)</small>

## struct `ConversationSummaryRevision : Hashable`

Summary-pane content that must restart the detail load when it changes.

`updatedAt` is a Firestore document revision — any write bumps it, including
writes that change nothing the summary pane renders. Keying detail work on
it let a background list refresh remount the summary mid-read: the loaded
detail was dropped, the seed row re-laid-out, and the detail refetched,
which reads as the summary flashing 2–3 times while scrolling a long
conversation (FC-selection-overlay-layout-loop class). This revision carries
only what the pane actually renders, so volatile metadata no longer bounces
the request token while the reader stays on the same conversation.

## struct `ConversationDetailRequestToken : Hashable`

A parent can replace a conversation row without changing its identity
(rename, folder move, processing completion, reprocessed summary). Keying
detail work only by ID leaves the open panel pinned to the old value, so
these visible revisions participate in the request identity as well.
`updatedAt` deliberately does not: it moves on writes that change nothing
here, and it alone was enough to remount the summary mid-read (see
``ConversationSummaryRevision``).
