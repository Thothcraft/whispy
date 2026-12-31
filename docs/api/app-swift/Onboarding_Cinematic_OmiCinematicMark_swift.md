# `OmiCinematicMark.swift`

<small>`Onboarding/Cinematic/OmiCinematicMark.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/Cinematic/OmiCinematicMark.swift)</small>

## enum `OmiCinematicPalette`

The cinematic's colours.

Deliberately **not** the app's semantic ladder, and this is the one surface where that is
correct. The app's tokens colour a *panel*, and flip with the system appearance so a panel is a
panel in both. The cinematic is not a panel — it is a dimmed *desktop*, and "dim" has to mean
darker in both appearances. Handing this surface to a semantic label colour would draw
near-black type on a near-black scrim in Light.

So: the scrim is black and everything on it is white, at the alphas the app uses for the same
roles. White is also exactly the neutral `INV-UI-1` asks for, and this surface spends no accent
at all — the intro has one thing to look at per beat and a hue would be a second.

## enum `OmiCinematicMark`

The eight-dot Omi mark's geometry and its comet pulse.

## struct `OmiCinematicMarkView : View`

The Omi mark, arriving one dot at a time and then pulsing.

Drawn as eight `Circle` views rather than into a `Canvas`, and that is load-bearing: the arrival
is an animated `Double` on the director, and SwiftUI can only interpolate it through animatable
modifiers (`scaleEffect`, `opacity`). A `Canvas` closure re-reads the value but is never
interpolated, so the same code inside one would snap through eight discrete steps.

## struct `OmiCinematicVesselMetrics : Equatable`

The metrics of the one object beats 2–5 share, per form.

Every field is interpolated by SwiftUI because the views holding them never change identity —
see the note at the top of this file.

## struct `OmiCinematicVessel : View`

The mark, the wordmark, the shell and the typed question, as one object.

## struct `OmiCinematicCaret : View`

The prompt's caret. Blinks on macOS's own cadence; static under Reduce Motion, where a blinking
bar is exactly the kind of motion the setting is asking us to stop.
