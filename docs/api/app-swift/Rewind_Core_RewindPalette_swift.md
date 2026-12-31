# `RewindPalette.swift`

<small>`Rewind/Core/RewindPalette.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindPalette.swift)</small>

## enum `RewindPalette`

The one place a per-app colour is decided, and the only colour in Rewind that is not a
semantic `Ink` token.

The exception is earned rather than convenient: an app's colour *is* its identity. It is how a
day of capture reads as a shape at a glance — this stretch was the browser, that one the editor
— and a semantic label colour cannot say that, because every app would get the same one.
Everything else in Rewind goes through `Ink`.

Three properties are load-bearing, and each one replaces a way the naive version failed.

**The hash must be stable across launches.** `String.hashValue` is seeded per process in Swift,
so an app keyed on it draws blue this morning and orange after a relaunch — which destroys the
only thing the colour is for, since recognising a day depends on the colours meaning the same
thing tomorrow. FNV-1a is computed here, in full, over the name's UTF-8: a fixed function with
fixed constants cannot drift with a toolchain or a process.

**The output must never contain the off-brand family.** A hash swept over all 360° emits one
for roughly a third of all apps, and that family is off-brand anywhere in the product
(`INV-UI-1`, `product/invariants/brand-ui.md`). Excluding it after the fact — clamping,
nudging, retrying the hash — leaves the property untested and one refactor away from returning.
The range simply does not contain it: every band below ends at or under `hueCeiling`, which
stops a clear distance short of pure blue and never reaches magenta, so no input can produce
one. `RewindPaletteTests` asserts that on the *rendered colour* of every value this can emit,
not on the constants.

**A continuous arc is not a palette; it is a gradient.** See `bands`.

## struct `Band : Sendable, Equatable`

One hue family, and the brightness at which that family is drawn.

Brightness is per band rather than global because HSB brightness is not lightness: at one
fixed value a yellow renders roughly three times as light as a blue, so a single constant
either lets the light hues go pale or drags the dark ones to near-black. Each band therefore
carries the brightness at which *its* hues land inside the legibility window described on
`bands`.

## struct `Swatch : Sendable, Equatable`

A colour this palette can emit, as the three numbers that produce it.

Returned instead of a `Color` so a guard can ask what a swatch *is* — how saturated, how
light — rather than only what it looks like after two different frameworks have rendered it.
