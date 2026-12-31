# `HomePresentationTokens.swift`

<small>`MainWindow/Pages/HomePresentationTokens.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/HomePresentationTokens.swift)</small>

## enum `HomePalette`

Home's token register, mapped onto the glass vocabulary.

These were hand-mixed near-blacks for a dark page. On the light-pinned glass panel
every one of them was the panel's own colour — the surface compiled and drew, and was
blank. Mapping the register (rather than its ~133 call sites) moves the whole page and
keeps `DashboardPage.swift` byte-for-byte at its line-count baseline.

Glass carries two type rungs, so `muted` and `faint` both resolve to `Ink.secondary`
rather than inventing a third that fails contrast on this ground.

## enum `HomeAskBarPalette`

The Home ask bar's action button, as colour rather than as statements inside a view.

A value for the reason `OmiToggleStyle.trackFill` is one: the bug these replaced was a *filled*
control whose fill and label were picked for a dark page — a white disc with a black arrow, a
white "Connect" capsule with black text — which on light glass is a disc you cannot see wearing
a glyph you can. That failure is a contrast ratio, so it belongs somewhere a hermetic test can
measure it (`GlassLegibilityTests`) instead of somewhere only a screenshot can.

The primary action is the ink itself: on this ground the heaviest thing available *is* the
label colour, and a stadium of it under `Ink.surface` type is the highest-contrast pairing the
palette can make without reaching for a hue.

## enum `HomeStatusState : Equatable`
