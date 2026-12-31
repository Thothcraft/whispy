# `SystemCaptureControls.swift`

<small>`FloatingControlBar/SystemCaptureControls.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/SystemCaptureControls.swift)</small>

## enum `SystemCaptureOutcome : Equatable, Sendable`

What happened when a surface asked to change a capture toggle.

Returned rather than acted on so the caller can reflect the real end state — a request
to enable that was refused must leave the control showing OFF, not the value the user
clicked.

## enum `AudioRecordingPermissionTransitionPolicy`

## enum `SystemCaptureControls`
