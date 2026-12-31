# `FloatingBarAdviceDelivery.swift`

<small>`FloatingControlBar/FloatingBarAdviceDelivery.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarAdviceDelivery.swift)</small>

## extension `FloatingControlBarManager`

Advice delivery bookkeeping shared by the floating-bar queue and presentation paths.

Keeping this policy in a small extension leaves the window/coordinator source focused on
presentation while preserving the exact-once terminal outcome and owner-fenced queue rules.
