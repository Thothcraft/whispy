# `ChatToolExecutor+DeviceToolPermissions.swift`

<small>`Providers/ChatToolExecutor+DeviceToolPermissions.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatToolExecutor+DeviceToolPermissions.swift)</small>

## extension `ChatToolExecutor`

Permission request/status handling for the grants only the device tool
surface needs. Onboarding never asks for these, so they stay out of
`onboardingPermissionTypes` and its status payload.
