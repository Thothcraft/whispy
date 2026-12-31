# `OmiCinematicWindows.swift`

<small>`Onboarding/Cinematic/OmiCinematicWindows.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/Cinematic/OmiCinematicWindows.swift)</small>

## enum `OmiCinematicGrid`

Where the windows settle, where they fly in from, and how they sit once they land.

Every value is a function of the window's index, with no randomness anywhere: a cinematic that
looks different on each run cannot be reviewed against a screenshot.

## struct `OmiCinematicWindowGrid : View`

Every window, flying in, settling, and then floating.

## struct `OmiCinematicView : View`

The whole cinematic: the scrim, the one object beats 2–4 build, the window field, and the two
controls that can stop it.
