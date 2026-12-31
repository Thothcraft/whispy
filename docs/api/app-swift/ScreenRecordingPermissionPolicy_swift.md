# `ScreenRecordingPermissionPolicy.swift`

<small>`ScreenRecordingPermissionPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ScreenRecordingPermissionPolicy.swift)</small>

## enum `ScreenRecordingPermissionPolicy`

## enum `ScreenCaptureConsentPolicy`

Policy for a capture attempt that ScreenCaptureKit rejected with "user declined
TCCs" — macOS re-confirming consent for app-built content filters
(`SCContentFilter(desktopIndependentWindow:)`), with the underlying grant intact.

The contract this encodes: a declined consent is TERMINAL for automatic capture.
Every retried capture opens a fresh session, and macOS re-arms the consent dialog
per session — the 3 s tick plus the 5 s recovery poll turned one due re-confirmation
into three dialogs in ten minutes on a live machine. So outside the known special
system modes, the only correct moves are: stop capturing, tell the user once, and
resume only on a human-scale signal (notification click, Settings toggle, app
re-activation).

## enum `DeclinedCaptureAction : Equatable`
