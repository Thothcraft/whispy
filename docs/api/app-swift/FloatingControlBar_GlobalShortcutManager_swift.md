# `GlobalShortcutManager.swift`

<small>`FloatingControlBar/GlobalShortcutManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/GlobalShortcutManager.swift)</small>

## class `GlobalShortcutManager : @unchecked Sendable`

Manages global keyboard shortcuts using Carbon APIs for the floating control bar.

### `stopObservingSettingsForTests()`

### `registerShortcuts()`

### `setRegistrationSuspended(_ suspended: Bool)`

### `registerAskOmi()`

### `validateAskOmiShortcutForOnboarding()`

Probe the selected Ask Omi chord while onboarding's local event monitor is armed. The monitor
intentionally suspends Carbon registration so it can observe the test press; this narrow probe
temporarily re-enables registration and then removes the probe before the stage advances. A
conflict therefore keeps onboarding active instead of claiming a shortcut that will not work
after the user finishes setup.

### `retainedTestHotKeyReferences()`

### `resetAskOmiRegistrationTraceForAutomation()`

### `askOmiRegistrationTraceForAutomation()`

### `triggerOpenOmiShortcutForAutomation()`

Drives the same dispatched Open Omi action as a registered Carbon event.

### `unregisterShortcuts()`

## struct `TestHotKeyReference : Hashable`

A test-owned stand-in for Carbon's opaque `EventHotKeyRef`.

## struct `HotKeyRegistrationAttempt`

The Carbon result pair that determines whether a hotkey is live. The real
registrar supplies its returned ref; DEBUG tests use an owned token that
travels through the same retention and unregister lifecycle.

## enum `HotKeyRegistrationOutcome : Equatable`

Outcome of a Carbon `RegisterEventHotKey` attempt, classified for telemetry.
