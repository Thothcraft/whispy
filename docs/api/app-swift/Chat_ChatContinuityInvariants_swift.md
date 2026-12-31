# `ChatContinuityInvariants.swift`

<small>`Chat/ChatContinuityInvariants.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatContinuityInvariants.swift)</small>

## enum `ProactiveNotificationKind : String, Equatable, CaseIterable`

## enum `ChatContinuityInvariants`

Pure INV-6 continuity helpers — prefer these over ad-hoc UI string/resource logic.
Behavioral tests call these APIs; source tripwires guard forbidden dual-write patterns.
