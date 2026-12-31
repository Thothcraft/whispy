# `SettingsSyncManager.swift`

<small>`ProactiveAssistants/Services/SettingsSyncManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/SettingsSyncManager.swift)</small>

## class `SettingsSyncManager`

### `syncFromServer()`

Pull settings from server and apply non-nil values to local singletons.

### `syncToServer()`

Push all current local settings to the server.

### `pushPartialUpdate(_ settings: AssistantSettingsResponse)`

Fire-and-forget partial update to server.

### `setUserScreenAnalysisEnabled(_ enabled: Bool, push: Bool = true)`

Records a user toggle on this Mac and pushes that one field.
A local off stays off across later account syncs until the user turns capture back on.

### `restoreScreenAnalysisDefaultForMigration()`

### `applyRemoteSettings(_ remote: AssistantSettingsResponse)`

Applies a server-authoritative snapshot, then notifies runtime owners to
reconcile services whose persisted intent may have changed after launch.
