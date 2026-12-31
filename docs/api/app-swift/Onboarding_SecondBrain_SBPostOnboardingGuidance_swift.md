# `SBPostOnboardingGuidance.swift`

<small>`Onboarding/SecondBrain/SBPostOnboardingGuidance.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/SBPostOnboardingGuidance.swift)</small>

## struct `SBSetupSnapshot : Equatable, Sendable`

The facts the Second Brain onboarding genuinely established about this
user's setup, reduced to a plain value type.

Deliberately free of `@MainActor`, `AppState`, and every live service so the
guidance rules below stay pure and unit-testable — and, more importantly, so
every rule has to state its precondition explicitly. A suggestion that
depends on a connector the user skipped or a permission they denied is worse
than no suggestion at all: it is the app confidently telling a new user to
ask something it cannot answer.

## enum `Listening : String, Equatable, Sendable`

## struct `SBOrientationCue : Equatable, Identifiable, Sendable`

A single "here is where I am and how you reach me" line.

Onboarding ends with the user knowing what Omi *is* and nothing about how to
summon it: the window closes and the app becomes invisible. These cues name
the real affordances — the menu bar item, the chord the user picked minutes
ago — and each one is emitted only when the affordance actually exists.

## enum `SBPostOnboardingGuidance`

Derives the post-onboarding guidance — "what do I do now" — from what the
user's setup can actually support.

The dashboard has rendered this guidance since it was written
(`TryAskingPopupView` / `PromptSuggestionBanner`), but nothing ever produced
it: `PostOnboardingPromptSuggestions.save(_:)` was called from exactly one
place, the retired paged-intro onboarding, so the live Second Brain flow
finished with an empty array and both surfaces stayed permanently gated off.

## extension `String`

## extension `SBOnboardingModel`

### `savePostOnboardingGuidance()`

Produce and persist the post-onboarding guidance. Called from the single
shared handoff both exit paths run, so the dashboard's suggestion surfaces
are populated whether the user finished or skipped.
