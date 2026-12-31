# `RewindSearchLayout.swift`

<small>`Rewind/UI/RewindSearchLayout.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/RewindSearchLayout.swift)</small>

## enum `RewindSearchLayout`

Every number the search surface is laid out from.

Sizes that already exist elsewhere are taken from there — the corner is `InkGlass.cornerRadius`,
the shadow margin is the shadow's own padding — and only the values this surface genuinely
introduces are stated here, each with what set it.

## enum `RewindSearchMetrics`

The one place the query's text is measured, so the chip and the text inside it cannot disagree.

## enum `RewindSearchInk`

The washes the search surface spends, and the reason each one is neutral.

`Ink` is the palette and this is not a second one — every value here is an alpha on `labelColor`,
so it darkens light glass and lightens dark glass instead of being one grey that is wrong in one
appearance. The rungs are the repository's own (`Ink.rowFill` / `Ink.rowFillHover` /
`PageGlass.chipFill(isActive:)`) rather than a private ladder, so a filter chip here and a filter
chip on any other page are visibly the same control.
