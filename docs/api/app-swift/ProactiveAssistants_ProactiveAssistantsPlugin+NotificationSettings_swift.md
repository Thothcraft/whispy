# `ProactiveAssistantsPlugin+NotificationSettings.swift`

<small>`ProactiveAssistants/ProactiveAssistantsPlugin+NotificationSettings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/ProactiveAssistantsPlugin+NotificationSettings.swift)</small>

## struct `UserNotificationSettingsSnapshot : Sendable`

Sendable values copied from the UserNotifications callback queue before any
app state is touched. UserNotifications currently invokes these callbacks on
a private XPC queue, which must never inherit MainActor work.

## struct `UserNotificationAuthorizationResult : Sendable`

## struct `UserNotificationDeliveryResult : Sendable`

## struct `ProactiveTestNotificationPayload : Sendable`

A Sendable copy of the bounded string fields accepted by the local
distributed-notification test bridge. `Notification.userInfo` is not
Sendable and must not cross from Foundation's delivery thread to MainActor.

## protocol `ProactiveSelectorNotificationCenter : AnyObject`

Selector-based Foundation observers can be called on the posting thread.
Keep the Objective-C entrypoint nonisolated, copy only Sendable values, and
perform the MainActor hop before touching the actor-isolated plugin.

### `addProactiveObserver(_ observer: NSObject, selector: Selector, name: Notification.Name)`

### `removeProactiveObserver(_ observer: NSObject, name: Notification.Name)`

## extension `NotificationCenter : ProactiveSelectorNotificationCenter`

### `addProactiveObserver(_ observer: NSObject, selector: Selector, name: Notification.Name)`

### `removeProactiveObserver(_ observer: NSObject, name: Notification.Name)`

## class `ProactiveTestNotificationObserver : NSObject, @unchecked Sendable`

### `register(in center: ProactiveSelectorNotificationCenter)`

### `unregister(from center: ProactiveSelectorNotificationCenter)`

## enum `UserNotificationCallbackBridge`

The sole boundary for completion-handler UserNotifications APIs.

System callback registration remains nonisolated and copies only Sendable
values. It then makes an explicit GCD hop before entering a MainActor
handler, preventing release builds from running actor-isolated work on the
framework's private XPC callback queue.
