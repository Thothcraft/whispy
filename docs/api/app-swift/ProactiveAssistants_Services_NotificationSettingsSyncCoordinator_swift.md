# `NotificationSettingsSyncCoordinator.swift`

<small>`ProactiveAssistants/Services/NotificationSettingsSyncCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/NotificationSettingsSyncCoordinator.swift)</small>

## protocol `NotificationSettingsRemote : Sendable`

Network seam for notification-settings GET/PATCH so the durable sync can be
exercised without a live backend.

### `update(enabled: Bool?, frequency: Int?)`

## struct `LiveNotificationSettingsRemote : NotificationSettingsRemote`

### `update(enabled: Bool?, frequency: Int?)`

## enum `NotificationSettingsSyncBackoff`

## class `NotificationSettingsSyncCoordinator`

### `start()`

Launch entry point. Also listens for later sign-in so a pending PATCH is
retried without opening Settings. Does not touch capture plugins.

### `cancel()`

### `enqueue(enabled: Bool?, frequency: Int, revision: Int)`

Serial PATCH of the desired pair. Failures leave the pending journal set and
arm bounded backoff until a later attempt completes the matching revision.

### `reconcile()`

Serialized GET/hydrate entry point: concurrent callers (launch, sign-in,
a Settings load) coalesce onto one tail so two GETs never race each other
or interleave their hydrate decisions.

### `waitUntilIdleForTesting()`

## enum `NotificationSettingsTelemetry`
