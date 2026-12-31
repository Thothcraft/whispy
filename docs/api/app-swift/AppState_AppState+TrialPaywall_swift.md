# `AppState+TrialPaywall.swift`

<small>`AppState/AppState+TrialPaywall.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+TrialPaywall.swift)</small>

## extension `AppState`

### `triggerUsageLimitPopup(reason: String)`

### `blockIfPaywalled(reason: String = "trial_expired")`

### `fetchTrialMetadata()`

### `applyDebugTrialMode(_ mode: String)`

### `mock(remaining: Int, expired: Bool)`

### `startTrialMetadataRefresh()`

### `stopTrialMetadataRefresh()`

### `isNotificationPermissionDenied()`

Check if notification permission was explicitly denied.

Reads the actual TCC answer (`notificationAuthorizationStatus`, cached from
`checkNotificationPermission()`) rather than inferring denial from "not yet
granted". `notDetermined` is not denied: it means the user was never asked,
and macOS typically will not even list an app under System Settings ->
Notifications until it has called `requestAuthorization` once — so routing
a never-asked user to "open System Settings" was a dead end. See
`NotificationPermissionPolicy.enableAction(for:)`, the single source of
truth this must never disagree with.

### `openNotificationPreferences()`

Open notification preferences in System Settings (directly to Omi's settings)
