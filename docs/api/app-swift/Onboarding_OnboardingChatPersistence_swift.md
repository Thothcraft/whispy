# `OnboardingChatPersistence.swift`

<small>`Onboarding/OnboardingChatPersistence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/OnboardingChatPersistence.swift)</small>

## enum `OnboardingChatPersistence`

Persists onboarding UI progress across app restarts (e.g. screen recording permission requires restart).
Messages are stored on the backend via the normal chat save path. Session identity is resolved
by the kernel via `surface_conversations` for the onboarding surface.
