# `DesktopAutomationPresentationCoordinator.swift`

<small>`Automation/DesktopAutomationPresentationCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Automation/DesktopAutomationPresentationCoordinator.swift)</small>

## enum `DesktopAutomationPresentationRoute : String, CaseIterable, Sendable`

## enum `DesktopAutomationPresentationTarget : Equatable, Sendable`

## struct `DesktopAutomationPresentationCommand : Equatable, Identifiable, Sendable`

## struct `DesktopAutomationPresentationReadinessGate : Equatable, Sendable`

Keeps automation-driven presentation work behind the same readiness
boundary that controls whether DesktopHomeView's real content is visible.
A command remains owned by the coordinator while loading and is returned,
unchanged, on the transition to interactive content.

## enum `DesktopAutomationPresentationGate : Equatable, Sendable`

## enum `DesktopAutomationPresentationFailure : Error, Equatable, Sendable`

## enum `DesktopAutomationPresentationResolution : Equatable, Sendable`

## protocol `DesktopAutomationPresentationTimeoutWaiting : Sendable`

### `waitForTimeout()`

## struct `DesktopAutomationPresentationTimeoutWaiter : DesktopAutomationPresentationTimeoutWaiting`

### `waitForTimeout()`

## protocol `DesktopAutomationPresentationCoordinating : AnyObject`

## enum `DesktopAutomationPresentationRequestResult : Equatable, Sendable`

## class `DesktopAutomationPresentationRequestHandler`
