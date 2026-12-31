# `OmiCinematicWindowArt.swift`

<small>`Onboarding/Cinematic/OmiCinematicWindowArt.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/Cinematic/OmiCinematicWindowArt.swift)</small>

## enum `OmiCinematicWindowInk`

The interior ladder of a synthetic window.

The shell keeps `OmiCinematicPalette` (`cardFill`, `hairline`) so a window sits on the same
ladder as the prompt shell above it. Only the *contents* need more steps than that palette
carries, and they are all white at fixed opacities over the scrim. No accent, no hue: macOS
offers the off-brand hue as a user-selectable system accent, so `NSColor.controlAccentColor`
would render it on those machines (`INV-UI-1`), and the cinematic is monochrome by design.

## enum `OmiCinematicWindowLayout : Hashable, Sendable`

What one synthetic window shows.

Every case carries numbers only. Adding a `String` payload here — an app name, a title, a
message — is the change this type exists to make impossible without a deliberate edit to the
type itself, which is a change a reviewer sees.

## struct `Turn : Hashable, Sendable`

One bubble in a `chat`.

## struct `Row : Hashable, Sendable`

One line in a `terminal`.

## struct `OmiCinematicWindowSpec : Identifiable, Hashable, Sendable`

One window: its layout, and the two chrome measurements that vary between windows.

## enum `OmiCinematicWindowDeck`

The windows beat 5 shows, in the order they land.

Fixed and ordered, with no randomness: a cinematic that composes itself differently on each run
cannot be reviewed against a screenshot. The order is chosen so no two neighbours in the 3-wide
grid have the same visual weight.

## struct `OmiCinematicWindowDrift : Equatable, Sendable`

Where a settled window sits relative to its slot, this instant.

## enum `OmiCinematicWindowMotion`

The slow float the settled field carries.

Every window on its own long period, none of them in step, drifting a few points and a fraction
of a degree. Amplitude scales with the window's resting scale, which is what makes the near ones
move more than the far ones.

## struct `OmiCinematicWindowView : View`

One synthetic window: chrome strip, body, hairline edge, ground shadow.

## struct `OmiCinematicWindowBody : View`

The interior of a window. One `switch`, one archetype each, all of it geometry.
