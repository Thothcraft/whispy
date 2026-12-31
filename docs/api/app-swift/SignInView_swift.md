# `SignInView.swift`

<small>`SignInView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/SignInView.swift)</small>

## struct `SignInView : View`

The first screen anyone ever sees, and therefore the one that has to be most obviously *this*
product rather than a template.

**It paints one ground, and the ground is the glass.** There was a full-bleed dune photograph here
under a black gradient, and it is gone rather than restyled: an opaque image edge to edge hid the
panel entirely and forced every label on this screen to be white. White type is what made this the
worst-affected screen in the light conversion — it survived only *because* the art under it was
dark. The blurred desktop is the backdrop now, the mark and the sentence are the design, and the
whole screen is two rungs of near-black type on one floating card (`onboardingScreen`).

It briefly had *no* ground at all: the art came off while `ShellWindowChrome` still installed a
window-wide glass slab, so a bare column was a column on glass. When that slab was retired in
favour of per-destination panels, this screen kept the bare column and got the wallpaper.

## struct `GoogleLogo : View`

Standard multicolor Google "G" logo
