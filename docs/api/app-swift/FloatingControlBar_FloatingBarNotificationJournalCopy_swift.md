# `FloatingBarNotificationJournalCopy.swift`

<small>`FloatingControlBar/FloatingBarNotificationJournalCopy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarNotificationJournalCopy.swift)</small>

## enum `ProactiveNotificationCopy`

Copy policy for proactive notifications across the floating-bar card and the
one chat row they journal into.

Two independent redundancies showed up live:
1. The director's title/body contract names the same referent twice
(`notificationJournalText` already drops a headline the body restates).
2. Several producers use the Settings category as the title (`Focus`,
`Insight`, `Memory Saved`). The chat row already prints that category as
`ProactiveNotificationBadge.label`, so journaling it as a first line made
the row say "Focus / Focus / meet with…".

## struct `CardLines : Equatable`

Lines the generic floating-bar card should draw. A category-only title
becomes a quiet caption so the actual content is the heading, matching the
Focus suggestion card and the meeting-share card.

## extension `FloatingControlBarManager`

Copy policy for the one chat row a proactive notification journals into.
