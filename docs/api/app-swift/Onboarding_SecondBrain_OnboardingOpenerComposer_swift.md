# `OnboardingOpenerComposer.swift`

<small>`Onboarding/SecondBrain/OnboardingOpenerComposer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/OnboardingOpenerComposer.swift)</small>

## struct `OnboardingMeetingBrief : Equatable`

One upcoming meeting distilled to just what the opener greeting needs.

## struct `OnboardingOpenerContent : Equatable`

The personalized first beat shown in the Chat tab the instant onboarding
finishes: a greeting addressed to the user by name + tappable starter
questions that fire real Omi queries.

## enum `OnboardingOpenerComposer`

Pure, deterministic composer for the post-onboarding opener. Kept free of
any live service or `@MainActor` state so it renders instantly at the
fragile handoff moment and is fully unit-testable. The caller supplies the
live inputs (name, listening mode, today's meetings, base starter chips).

## enum `ListeningMode : Equatable`
