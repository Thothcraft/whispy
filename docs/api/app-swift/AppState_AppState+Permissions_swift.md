# `AppState+Permissions.swift`

<small>`AppState/AppState+Permissions.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+Permissions.swift)</small>

## class `AppKitSheetAlertPresenter : DesktopAlertPresenting`

### `present(title: String, message: String, completion: (@MainActor () -> Void)? = nil)`

### `pauseQueueUntilAppActive()`

## struct `AppKitAlertOperations`

## struct `AccessibilityProbeTargets : Sendable, Equatable`

The AppKit lookups the accessibility probe depends on, read once on the main
actor and handed to the probe as plain values so the expensive cross-process
AX round trips can run off it.

## struct `AccessibilityProbeCandidate : Sendable, Equatable`

## enum `AccessibilityAXProbeResult : String, Sendable, Equatable`

What a real AX call was able to establish.

Tri-state on purpose. The old probe collapsed "this app cannot answer" into "accessibility
works", so `notImplemented`, `attributeUnsupported`, an unknown error, and a missing frontmost
process all read as a healthy permission. A probe that cannot tell must not move the verdict.

## struct `AccessibilityProbeSignals : Sendable, Equatable`

What the accessibility probes observed. Kept separate from the decision so
the decision is a pure function that can be exercised for every combination
without a live TCC database.

## enum `NotificationPermissionEnableAction : Equatable`

## enum `NotificationPermissionPolicy`

## extension `AppState`

### `openScreenRecordingPreferences()`

### `openAutomationPreferences()`

### `requestNotificationPermission()`

### `repairNotificationAndFallback()`

Compatibility entry point for older settings surfaces. A normal permission click must never
unregister the app or restart usernoted/NotificationCenter: those operations close system UI,
invalidate in-flight authorization callbacks, and make the toggle appear stuck.

### `checkAllPermissions()`

Check and update all permission states

### `checkBluetoothPermission()`

Check Bluetooth permission status
Bluetooth is considered "granted" if state is poweredOn or poweredOff (allowed but BT off)
IMPORTANT: Only call this after initializeBluetoothIfNeeded() has been called

### `triggerBluetoothPermission()`

Trigger Bluetooth permission by attempting to scan
On macOS, the permission dialog only appears when actually using Bluetooth

### `isBluetoothPermissionDenied()`

Check if Bluetooth permission was explicitly denied
Returns false if Bluetooth hasn't been initialized yet (to avoid triggering permission prompt)

### `isBluetoothUnsupported()`

Check if Bluetooth is reported as unsupported (may be macOS version issue)
Returns false if Bluetooth hasn't been initialized yet (to avoid triggering permission prompt)

### `openFullDiskAccessPreferences()`

Open Bluetooth preferences in System Settings
Open Full Disk Access preferences in System Settings

### `openBluetoothPreferences()`

### `checkNotificationPermission()`

Check notification permission status and alert style

### `refreshNotificationPermissionAfterSystemSettings()`

Notification settings may take a short moment to propagate after System Settings changes.
Re-read a bounded number of times and let the generation fence discard stale callbacks.

### `checkScreenRecordingPermission()`

Check screen recording permission status

### `checkAutomationPermission()`

Check automation permission without triggering a prompt
Uses AEDeterminePermissionToAutomateTarget to query TCC status for System Events

Fire-and-forget: the result lands one turn later. Anything that reads
`hasAutomationPermission` on the next line must `await
refreshAutomationPermission()` instead — see its doc comment.

### `checkAccessibilityPermission()`

Check accessibility permission status
AXIsProcessTrusted() can return stale data after macOS updates or app re-signs,
so we also do a functional AX test to detect the "broken" state.

### `refreshPermissionsForSettingsPage()`

Probe the permissions the Settings page shows, regardless of `usesLazyDevPermissions`.

`checkAllPermissions()` skips accessibility, automation, and full-disk access on named dev
bundles, which is the right trade at *startup* — those probes are slow and can prompt. It is
the wrong trade on the page whose entire job is to report those permissions: the row would
read "Not Granted" forever on a dev build, including right after the user granted it.

### `startAccessibilityChangeObserver()`

Watch the system's own accessibility-database signal.

macOS posts `com.apple.accessibility.api` when the AX permission set changes. Without it the
state only refreshes when the app is activated, so a user who grants the permission and stays
in System Settings sees nothing move.

### `checkFullDiskAccess()`

Check Full Disk Access by probing FDA-protected paths.
The TCC database query is unreliable on macOS 15+ (schema changes, ad-hoc signing),
so we probe actual protected directories instead.

### `isAccessibilityPermissionDenied()`

Check if accessibility permission was denied. Onboarding writes a durable skip
marker, so a deliberate "Skip for now" never reads as denied — macOS exposes no
denied/notDetermined distinction for AX to ask the system directly.

### `triggerAccessibilityPermission()`

Trigger accessibility permission prompt

### `openAccessibilityPreferences()`

Open Accessibility preferences in System Settings

### `resetAccessibilityPermissionAndRestart()`

Reset accessibility permission via tccutil and restart the app.
Mirrors ScreenCaptureService.resetScreenCapturePermissionAndRestart().

### `showPermissionAlert()`

### `showAlert(title: String, message: String, completion: (@MainActor () -> Void)? = nil)`
