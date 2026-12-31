# `StartupSystemMaintenancePolicy.swift`

<small>`Startup/StartupSystemMaintenancePolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Startup/StartupSystemMaintenancePolicy.swift)</small>

## struct `StartupSystemMaintenanceCommand : Equatable, Sendable`

## enum `StartupSystemMaintenancePolicy`

System commands allowed during normal app startup.

Keep this list bundle-local. Launching Omi must not mutate shared macOS
services such as the Dock or icon cache agents.
