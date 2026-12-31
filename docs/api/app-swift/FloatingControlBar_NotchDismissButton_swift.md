# `NotchDismissButton.swift`

<small>`FloatingControlBar/NotchDismissButton.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/NotchDismissButton.swift)</small>

## struct `NotchDismissButton : View`

`DismissButton` for the notch's black glass: the one close control every floating-bar card
uses.

`DismissButton` itself draws with `GlassShellChrome`'s light-panel Ink ladder, which is
near-black on this surface (see `NotchGlassChrome.swift`), so the notch gets this variant with
the same glyph, the same "Dismiss (Esc)" label, and `NotchGlass` colors. The target is
`NotchDismissButton.diameter` (24 pt), the minimum click size; the cards it sat on used an
18 pt circle with three different labels, and one had none.

## extension `View`

## Functions

### `makeBody(configuration: Configuration)`
