# `ChatToolExecutor+DeviceTools.swift`

<small>`Providers/ChatToolExecutor+DeviceTools.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatToolExecutor+DeviceTools.swift)</small>

## extension `ChatToolExecutor`

Executors for the on-device tool surface: Contacts lookup, Messages reads,
Messages sending, and AppleScript actuation.

Every executor returns JSON with an `ok` flag plus a `reason` code on
failure. When the failure is a missing macOS permission the payload also
carries `next_tool` so the agent asks for that one permission instead of
guessing, matching the shape `permissionRequiredMessage` already uses.
