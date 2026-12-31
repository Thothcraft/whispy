# `ScreenCaptureTargetPolicy.swift`

<small>`ProactiveAssistants/Core/ScreenCaptureTargetPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/ScreenCaptureTargetPolicy.swift)</small>

## enum `ScreenCaptureTargetPolicy`

System-owned foreground targets that ScreenCaptureKit must not treat as
ordinary user windows. They are transient during login, lock, and sleep
transitions, so capture should stay armed and wait for the next app.
