# `ConferencingApps.swift`

<small>`ConferencingApps.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ConferencingApps.swift)</small>

## enum `ConferencingApps`

Shared catalog of conferencing / video-call apps plus the logic for deciding whether a
window (or the whole screen) indicates an active call ("meeting").

Single source of truth shared by:
- `MeetingDetector`, which gates meetings-only capture and rotates Always-mode conversations, and
- `ProactiveAssistantsPlugin`, which throttles screen capture while a call app is frontmost.
