# `MeetingActionItemBannerService.swift`

<small>`ProactiveAssistants/Services/MeetingActionItemBannerService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/MeetingActionItemBannerService.swift)</small>

## enum `MeetingSummaryNotificationSettings`

## enum `MeetingActionItemBannerPolicy`

Pure decision logic for the meeting action-item completion banner, kept
static and value-typed so filtering, formatting, and dedup are unit-testable
without a backend or notification center.

## class `MeetingActionItemBannerService`

### `activate()`

Install the completion observer. Idempotent; called once at launch so the
banner works regardless of which window (if any) is open.

### `handleMeetingCompletion(_ completion: MeetingCompletionNotification)`

### `waitForPendingRecommendations()`

Await all fetches started so far. Test seam; production never blocks on it.
