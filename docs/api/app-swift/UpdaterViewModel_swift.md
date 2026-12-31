# `UpdaterViewModel.swift`

<small>`UpdaterViewModel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/UpdaterViewModel.swift)</small>

## enum `UpdateChannel : String, CaseIterable`

Update channel for staged releases

## enum `UpdateFailureReason : String, Sendable`

## struct `UpdateFailureDiagnostics : Equatable, Sendable`

## struct `UpdateAnalyticsContext`

## struct `UpdateItemAnalytics`

## class `UpdaterDelegate : NSObject, SPUUpdaterDelegate`

Delegate to track Sparkle update events for analytics

### `beginCheck(trigger: UpdateCheckTrigger)`

### `updater(_ updater: SPUUpdater, mayPerform check: SPUUpdateCheck)`

Called when Sparkle is about to check for updates (permission gate)

### `updaterDidNotFindUpdate(_ updater: SPUUpdater)`

Called when no update is available

### `allowedChannels(for updater: SPUUpdater)`

Tells Sparkle which non-default channels this client wants to see.
Channels are additive: the default (stable) channel is always included.
Reads `AppBuild.currentUpdateChannel` so the Omi Beta identity stays pinned
to the beta channel no matter what the defaults key says.

## class `DeferredUpdateInstall`

### `start(now: Date = Date())`

### `cancel()`

Cancel a pending quiet-moment wait. After cancel, ``install`` will not run.

## class `UpdaterViewModel : ObservableObject`

### `checkForUpdates()`

Manually check for updates

### `checkForUpdatesInBackground()`

Background update check (no UI). Used after channel changes.

### `applyManagedUpdatePolicy()`

Force the runtime update policy:
- release builds: always auto-check + auto-install
- dev builds: keep both disabled to avoid replacing the local app

### `checkForUpdatesImmediatelyAfterLaunchIfNeeded()`

Trigger one immediate silent update check right after launch.
Sparkle recommends calling this only immediately after starting the updater.
