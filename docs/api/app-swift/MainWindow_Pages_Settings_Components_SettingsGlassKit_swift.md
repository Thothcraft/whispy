# `SettingsGlassKit.swift`

<small>`MainWindow/Pages/Settings/Components/SettingsGlassKit.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Components/SettingsGlassKit.swift)</small>

## enum `SettingsGlassMetrics`

The metrics every Settings pane shares.

A separate namespace from `InkLayout`, which describes the *onboarding card* — a reading column
centred on a 560 pt panel with 34 pt margins. A settings pane is a list, not a reading column, and
it is denser than anything `InkLayout` sizes: these values come from the measured settings kit and
they would be wrong for a hero card, which is exactly why they are not mixed in with it.

## enum `SettingsInk`

The states these surfaces need that `Ink` has no name for.

`Ink` is deliberately small: one accent, one error, one live indicator. Settings has a fourth
state those three cannot express — *attention, but nothing is broken*: a trial with an hour left,
a permission the user has not answered yet, a plan about to lapse. Colouring it `Ink.errorRed`
cries wolf, and colouring it `Ink.secondary` says nothing at all.

It follows the same construction rule as every colour in `Ink`, which is what makes it part of the
same palette rather than a literal smuggled in beside one: a **named system colour**, so it tracks
the appearance and brightens under Increase Contrast, and never a hand-mixed hue. It lives here
rather than in `Ink` because it is a Settings vocabulary word — nothing on the onboarding glass
has a caution state — and `Ink` earns its authority by staying the smaller list.

## struct `SettingsIconTile : View`

The rounded tile an icon sits in at the head of a row.

A tile rather than a bare glyph: rows carry SF Symbols of wildly different optical weight
(`bell`, `creditcard`, `wrench.and.screwdriver`), and a fixed 26 pt ground is what makes a column
of them line up instead of shimmering.

## struct `SettingsKeyHint : View`

A printed keyboard chord: monospaced, in a faint pill, and never a control.

It is `accessibilityLabel`led rather than left as bare glyphs because "⌘ ⇧ O" read aloud
character by character is noise.

## struct `SettingsRowDivider : View`

The hairline between two rows in a card, inset so it starts where the copy does rather than
running under the icon tile.

It is `GlassSeparator` (`GlassContentChrome.swift`) with an inset, and **not** a `Divider`,
because a `Divider` in this design system cannot be given the system's colour: the twenty-eight
rules that used to be spelled `Divider().background(Ink.hairline)` were all silently drawing the
untinted system separator. `.background` paints *behind* the line a `Divider` draws rather than
through it, so the tint never reached a pixel while the call site read, at a glance, like a
deliberate choice. A `Rectangle` filled with `Ink.separator` has no such gap between what it says
and what it draws, which is the whole reason to have one shared word for a rule.

## struct `SettingsGlassRow <Control: View>: View`

An icon tile, a title, a smaller secondary subtitle, an optional printed chord, and a control.

Everything a pane needs to vary is a parameter rather than a second row type. The row draws **no
background of its own** — `SettingsGlassSection` owns the card, and a row that also filled would
be a second ground stacked on the first.

## extension `SettingsGlassRow where Control == EmptyView`

## struct `SettingsGlassSection <Content: View>: View`

A titled group on a card: an 11 pt semibold heading over an `Ink.rowFill` card with a
`Ink.separator` hairline, and an optional footnote under it.

This is the shape a macOS settings pane uses, and it is the reason the rows themselves draw no
background: the card is the ground, once, for however many rows sit on it.

## extension `View`

### `settingsGlassCard(radius: CGFloat = SettingsGlassMetrics.cardRadius)`

The card a settings block sits on: `Ink.rowFill` behind a `Ink.separator` hairline, cut to the
card corner.

Distinct from `inkGlassPanel(…)`, which is *the glass* — the material, the scrim and the 22 pt
corner. Nothing inside a pane may wear that: the window already does, and a second piece of
glass inside the first is the "two grounds" failure `InkGlass` exists to prevent.

### `settingsGlassWell(radius: CGFloat = SettingsGlassMetrics.controlRadius)`

A control's own ground inside a row — a text field, a stepper, a small well.

Fainter than a card and outlined in `Ink.hairline` rather than `Ink.separator`, because this is
the edge of something the user is meant to press or type into: a rule between blocks and the
outline of a control are different jobs and `Ink` keeps two values for them.

## struct `SettingsGlassPaneScroll <Content: View>: View`

The scroll container a pane's content sits in, so paddings cannot drift between panes.

## struct `SettingsStatusChip : View`

A one-word state chip: `Granted`, `Beta`, `Connected`.

Its tint is the whole message, so it takes a colour rather than a boolean — but it composes the
ground from that colour instead of taking a second one, because a chip whose fill and label were
chosen independently is a contrast pair nobody keeps true.

**The tint is the dot, not the word.** Setting the *label* in the tint over a wash of the same
tint was the obvious reading of "compose the ground from the colour", and on this light panel it
does not survive a measurement: `systemGreen` is a light hue (relative luminance ≈ 0.45), so
`Granted` in green over 14% green measures about **1.6:1** — the word was there and could not be
read, which is the whole job of a status chip. `systemOrange` lands at ≈2.2:1 and `systemRed` at
≈3.5:1, so every state this chip has was under AA and the healthy one was the worst.

Darkening the hue is not available: these are *named system colours* on purpose (see `Ink`), and
a hand-mixed dark green is exactly the hand-mixed hue this palette exists to keep out. So the
colour moves to a 6 pt disc — a graphical object, which WCAG asks 3:1 of and which `systemGreen`
clears against this ground — and the word takes `Ink.primary`. The state still reads as colour at
a glance, and it also reads as words, which it did not before.
