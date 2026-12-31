# `OnboardingLoadingAnimation.swift`

<small>`FileIndexing/OnboardingLoadingAnimation.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FileIndexing/OnboardingLoadingAnimation.swift)</small>

## struct `OnboardingLoadingAnimation : View`

Orbital ring loading animation for the onboarding file-indexing step.
Renders a partial gradient arc that fills as `progress` increases,
orbiting glow particles, and a breathing center pulse.

Every mark was `Color.white` on a near-black card, which on the light-pinned panel is the panel
— the whole animation drew nothing. It is `Ink` throughout now, so it darkens on light glass and
lightens on a dark mat from one set of values.
