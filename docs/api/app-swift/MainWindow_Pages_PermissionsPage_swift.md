# `PermissionsPage.swift`

<small>`MainWindow/Pages/PermissionsPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/PermissionsPage.swift)</small>

## struct `PermissionsPage : View`

## extension `PermissionGrantedRow where Trailing == EmptyView`

## struct `MicrophonePermissionSection : View`

## struct `ScreenRecordingPermissionSection : View`

## struct `SystemAudioPermissionSection : View`

## struct `NotificationPermissionSection : View`

## struct `AccessibilityPermissionSection : View`

Accessibility is what lets Omi read *what* the user is looking at — the URL of the tab, the
path of the open document — rather than only that some window was frontmost. Without it the
work index still records every visit, but every handle degrades to the window title it was
meant to replace, and nothing anywhere says so.

Three states, because macOS has three. Ungranted is the ordinary ask. Granted-and-working is
a compact row. Granted-but-broken is its own thing: TCC reports the toggle on while the AX
calls behind it fail, which is what an app update or a re-sign leaves behind, and the switch
in System Settings looks correct the whole time. That state needs remove-and-re-add, not
another grant, so it says so.

## struct `BluetoothPermissionSection : View`

How Omi talks to the physical wearable at all — `BluetoothManager` opens a `CBCentralManager`
to scan and connect. Denial breaks pairing and device audio with nothing else to show for it.

## struct `FullDiskAccessPermissionSection : View`

Reads Apple Notes for memories, and backs the chat agent's file scan. Feature-scoped, but a
revocation is otherwise only discoverable by asking the assistant and watching it fail.

## struct `AutomationPermissionSection : View`

Drives the System Events AppleScript paths. The narrowest of the three, and the one most
likely to be denied by a user who clicked through a prompt once and never saw it again.
