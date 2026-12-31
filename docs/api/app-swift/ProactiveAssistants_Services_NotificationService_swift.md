# `NotificationService.swift`

<small>`ProactiveAssistants/Services/NotificationService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/NotificationService.swift)</small>

## extension `Notification .Name`

## class `NotificationPresentationReceipt`

### `record()`

## enum `NotificationSound`

Sound options for notifications

## enum `NotificationDeliveryMode : Equatable`

Named delivery intent for notifications that must not become Chat rows.
The default preserves the existing floating-bar presentation and journaling
path; system-banner-only callers still pass every owner, toggle, and
frequency gate in `NotificationService` before reaching UserNotifications.

## class `NotificationService : NSObject, UNUserNotificationCenterDelegate`

### `lastProactivePresentationAtForCurrentOwner()`

### `hasCurrentNotificationMetadataForTesting(id: String)`

## enum `OpenAction : Equatable`

What tapping a delivered banner does, beyond recording that it was tapped.

Tapping a notification is a request to *see the thing it is about*. A banner whose tap only
fires analytics is worse than no banner: it interrupts, then refuses. This names the cases
where the app owes the user a destination.

## struct `PresenceSignals : Equatable`

The two ways other people being around changes what a proactive nudge costs.
