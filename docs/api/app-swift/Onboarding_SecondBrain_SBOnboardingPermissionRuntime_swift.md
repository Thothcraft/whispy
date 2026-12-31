# `SBOnboardingPermissionRuntime.swift`

<small>`Onboarding/SecondBrain/SBOnboardingPermissionRuntime.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/SBOnboardingPermissionRuntime.swift)</small>

## enum `SBPermissionRelaunchGate`

Which onboarding permission rows can be blocked by a grant this process is
unable to act on, however real it is in System Settings.

macOS evaluates the Screen Recording grant once per window-server
connection — at launch. A grant that lands while Omi is running is on in
System Settings and dead here: capture cannot produce a frame until the app
relaunches. Marking the row "on" from the preflight and advancing (what this
flow used to do) walks the user straight into the live screen demo, which
then claims "I can see it" over a capture path that is silently dead.

## enum `SBPermissionStepAction : Equatable`

What a permission step's primary button does right now.

## enum `SBAutomationConsent`

The Automation TCC request, isolated so it can be swapped in tests and so
the blocking call has one owner.

## struct `Outcome : Sendable, Equatable`

What the request observed, and by which mechanism.

## extension `SBOnboardingModel`

### `permissionNeedsRelaunch(_ key: String)`

True when `key`'s grant exists but this process cannot act on it.

### `permissionPrimaryAction(_ key: String)`

What the step's primary button must do. The view renders from this, so the
escape hatches are a property of the model rather than of a layout.

### `acceptPermissionRelaunch(_ key: String)`

### `refreshPermCheckOffMain(_ key: String)`

Off-main variant of `refreshPermCheck`.

Accessibility, Full Disk Access and Automation are probed by cross-process
round trips: `AXUIElementCopyAttributeValue` against the frontmost app and
possibly Finder, `CGEvent.tapCreate`, `contentsOfDirectory` on a
TCC-protected directory, and an Apple Event permission lookup. A 20s poll
runs those forty times; on the main actor that is the onboarding window's
entire frame budget.

### `recheckActivePermission()`

Re-probe the permission the visible step gates on. Wired to
`NSApplication.didBecomeActiveNotification`.

Granting in System Settings means leaving Omi and coming back, so that
return is the signal a grant may have landed. The 20s poll is only a
backstop for a grant made without ever switching apps — Full Disk Access
and Accessibility (open Settings → authenticate → toggle) routinely
outlive it, and before this the flow simply went deaf at that point.

### `recheckPermission(_ key: String)`

The "Waiting for macOS…" button, which used to be `.disabled` for the
entire poll — a user who had already granted had no way to say so.
