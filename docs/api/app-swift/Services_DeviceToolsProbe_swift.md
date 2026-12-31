# `DeviceToolsProbe.swift`

<small>`Services/DeviceToolsProbe.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/DeviceToolsProbe.swift)</small>

## enum `DeviceToolsProbe`

Hermetic probe for the on-device tool surface, driven by the automation
bridge action `device_tools_probe`.

Every branch is deterministic on any machine and on CI: a deliberately
absent Messages store, a send rejected on validation before Messages.app is
contacted, and an AppleScript that only echoes its own argv. None of it
requires Full Disk Access, Automation, or Contacts to be granted, and none
of it touches the user's real message history or delivers a message.
