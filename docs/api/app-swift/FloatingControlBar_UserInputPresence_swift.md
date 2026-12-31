# `UserInputPresence.swift`

<small>`FloatingControlBar/UserInputPresence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/UserInputPresence.swift)</small>

## enum `UserInputPresence`

Seconds since the last HID (keyboard/mouse) input event, for presence-gated
hub warming. Same `kCGAnyInputEventType` sentinel ProactiveAssistantsPlugin
uses: the C header defines it as `((CGEventType)(~0))` and it is not bridged
to a Swift `CGEventType` case. Querying a concrete case (e.g. `.null`) would
measure time since that one event type and report the user as always idle.
