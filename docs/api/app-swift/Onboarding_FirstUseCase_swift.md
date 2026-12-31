# `FirstUseCase.swift`

<small>`Onboarding/FirstUseCase.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/FirstUseCase.swift)</small>

## struct `FirstUseCase : Identifiable, Equatable, Sendable`

One of the things new users most often do with Omi first, paired with the site that hosts it and
the question Omi answers well there.

The popup that closes onboarding used to list generic questions ("What should I do today?"). Those
answer *what could I ask*, but a new user's real blocker is *where do I go to see this work*. Each
case here names a concrete place, opens it, and puts the matching question in the bar, so the
first ask happens on a screen where the answer is visibly grounded in what is on it.

## enum `FirstUseCaseLauncher`

"Try it now": open the site. Nothing is typed anywhere on the user's behalf — the notch is not a
text surface, and the main chat is theirs to fill — so the case is a place to go, not a prompt.
