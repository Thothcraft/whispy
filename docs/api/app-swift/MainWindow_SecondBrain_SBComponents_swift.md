# `SBComponents.swift`

<small>`MainWindow/SecondBrain/SBComponents.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/SecondBrain/SBComponents.swift)</small>

## extension `SBInk`

## struct `SBLogo : View`

The 8-dot Omi mark, tinted to the current ink. Spins ONLY while Omi is
actively working (listening / thinking) — never decoratively.

## enum `OmiBrandMarkAsset`

Resolves the packaged Omi mark without depending on a single bundle's
registration order. Named, signed app bundles load the SwiftPM resource
bundle beneath `Contents/Resources`, while tests and preview hosts can make
it available through one of the already-loaded bundles instead.

## struct `SBSectionLabel : View`

## struct `SBInkButton : View`

The primary action: `Ink.primary` fill, `Ink.surface` label — the label ladder inverted, which is
high-contrast in both appearances by construction and owes no second colour pair.

## struct `SBOutlineButton : View`

## extension `View`

### `sbCard(radius: CGFloat = PageGlass.cardRadius, stroke: SBInk = .w09)`

A card on the panel. Delegates to the shared content chrome so a card here and a card on a
content page cannot disagree; `stroke` is retained for source compatibility and ignored,
because a card's outline is `Ink.separator` and nothing else.

## struct `SBToggleSwitch : View`

## struct `SBHairlineRow <Trailing: View>: View`

A single tappable row with a 1px hairline separator underneath — the design's
core list primitive (rows, not cards).

## extension `SBHairlineRow where Trailing == EmptyView`

## Functions

### `body(content: Content)`
