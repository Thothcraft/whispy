# `FloatingBarLaunchPolicy.swift`

<small>`FloatingControlBar/FloatingBarLaunchPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarLaunchPolicy.swift)</small>

## enum `FloatingBarLaunchContext`

Product-level launch policy for the floating bar.

Invariant: normal signed-in Desktop launch must show the floating bar whenever
the user has it enabled, even on notched displays. Deferred reveal is reserved
for explicit opt-in contexts (onboarding/demo/minimal mode) where hiding until
first Push-to-Talk is the intended UX.

## enum `FloatingBarLaunchPresentation : Equatable`

## enum `FloatingBarPresentationRequest`

A temporary snooze silences passive floating-bar presentation, but it must
never swallow a direct request to talk. Settings-hidden and snoozed bars
therefore share the same Push-to-Talk reveal behavior.

## enum `FloatingBarPresentationPolicy`

## struct `FloatingBarLaunchPolicy`

## enum `FloatingBarDurableVisibilityPolicy`

When AppKit or an onboarding demo has ordered the notch out, decide whether
the user's durable bar should come back. Disabled and snoozed bars stay
hidden. A session that has never presented the bar (deferred until first
Push-to-Talk) also stays hidden — Space switches must not promote it.

## enum `FloatingBarPlacementScreenPolicy`

Where the notch may land after a Space / display reassignment.

The main Omi shell is often the key window on another display. Using that
screen to recenter or to flip island vs pill parks a notch-sized panel in
the middle of the laptop — or draws pill chrome inside the camera housing.

## enum `FloatingBarNotchRevealPolicy`

Scale of the idle island. Retract animates to `retractedProgress`; anything
that cancels that animation without `orderOut` must land back on
`revealedProgress` or the chrome stays scaled into the camera housing.
