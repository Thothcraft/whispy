# `AnalyticsManager+OnboardingSteps.swift`

<small>`Onboarding/SecondBrain/AnalyticsManager+OnboardingSteps.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/AnalyticsManager+OnboardingSteps.swift)</small>

## enum `OnboardingStepTelemetry`

One event per live Second Brain onboarding step. Bounded dimensions only: the
step's enum name, its index, dwell time, whether it was skipped, how it was
exited, and — for the seven permission steps — which permission and whether
it was granted. Never names, roles, page copy, or other free text.

## enum `ExitReason : String, Equatable, CaseIterable`

How the step was left. Closed set: a skip-rate on `skipped` cannot tell a
user "Skip for now" from a permission page the user never saw.

## extension `SBOnboardingModel .Step`

## extension `AnalyticsManager`

## extension `SBOnboardingModel`

### `recordStepExit(skipped skippedOverride: Bool? = nil)`

Fire the current step's event. `skipped` is inferred from the permission
outcome when this is a permission step; pass an override for the rest-of-
onboarding escape hatch, which exits a non-permission step as a skip.

### `recordJumpedPermissionSteps(from intended: Step, to landed: Step)`

Permission steps `firstUnaskedStep` jumps because they are already granted
still have to appear in the sequential funnel, or a pre-granted mic looks
like a drop-off. Elapsed time is zero: the user never saw the page.
`skipped` stays true so existing funnel math still counts the step as
reached; `exit_reason` is `auto_granted` so a skip-rate does not.
