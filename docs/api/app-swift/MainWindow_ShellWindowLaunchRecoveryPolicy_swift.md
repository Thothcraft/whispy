# `ShellWindowLaunchRecoveryPolicy.swift`

<small>`MainWindow/ShellWindowLaunchRecoveryPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ShellWindowLaunchRecoveryPolicy.swift)</small>

## enum `ShellWindowLaunchRecoveryPolicy`

Recovery policy for the first shell window on launch.

SwiftUI may not have mounted the `main` scene by the time the application delegate receives
`applicationDidFinishLaunching`.  Keep the recovery finite and deterministic: ask SwiftUI for
the scene at the first probe, give it a few probes to mount, and periodically ask again in case
the environment action was not registered yet.

## enum `Decision : Equatable`
