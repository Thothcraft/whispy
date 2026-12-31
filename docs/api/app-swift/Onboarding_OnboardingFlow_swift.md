# `OnboardingFlow.swift`

<small>`Onboarding/OnboardingFlow.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/OnboardingFlow.swift)</small>

## enum `OnboardingFlow`

## enum `CompletionOwnerReconciliation : Equatable`

## struct `Phase`

The pages grouped into the four user-facing phases the segmented progress
bar shows. Ranges must tile `steps` contiguously and completely — a test
asserts this so a step added to `steps` can't silently fall outside every
phase.

## enum `ArrowNavigation : Equatable`

What a bare arrow key does at `step`. Left/up go back one step; right/down
jump forward when the next step is cleared or skippable, and otherwise
defer to the step's own Continue gating (the caller re-issues the default
action). Non-arrow key codes navigate nothing.

## enum `PermissionContinueAction : Equatable`

What pressing Continue does on a granted permission step. Granting alone
never navigates: the user stays on the page until they explicitly
continue. The reopen offer is a runtime decision — it fires only when a
grant can't apply to the running process (screen recording granted after
launch), never from static step config: a process that already relaunched
after the grant advances like any other step.
