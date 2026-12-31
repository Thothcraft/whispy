# `DesktopAutomationBridge+ChatFirst.swift`

<small>`DesktopAutomationBridge+ChatFirst.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/DesktopAutomationBridge+ChatFirst.swift)</small>

## struct `DesktopAutomationNavigationRequest : Codable`

## enum `DesktopAutomationNavigationDelivery`

The single handoff from the HTTP bridge into the mounted SwiftUI shell. Keeping activation in the
same value as the route prevents a cursor-free request from silently defaulting back to foreground
activation when it crosses NotificationCenter.

## enum `DesktopAutomationNavigationResponseMode : Equatable`

Selects whether `/navigate` measures command acknowledgement or waits for
the destination view to mount. The default remains the historical mounted
visibility contract; responsiveness probes explicitly opt into the faster
acknowledgement phase and then wait on state independently.

## extension `DesktopAutomationBridge`

Cohort-shell visibility proof for the non-production automation bridge.
The bridge reports success only after the target route has actually mounted.

## enum `DesktopAutomationNavigationVisibilityPolicy`

Visibility comparison retained separately from the HTTP bridge so it has no
access to shell state beyond the sampled snapshot.
