# `ChatQuotaBannerView.swift`

<small>`MainWindow/Components/ChatQuotaBannerView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatQuotaBannerView.swift)</small>

## struct `ChatQuotaBannerView : View`

The chat-quota warning card that sits directly above the composer.

One quiet line in `ChatErrorCard`'s idiom — tinted wash, tinted hairline,
severity glyph, one CTA pill — so the warning costs the composer a single
row and never pushes the conversation around. Severity lives in one hue:
outline orange at 90%, filled orange at the allowance, and only a
hard-capped plan, where sends are actually refused, borrows the error red.
`PageGlass.warning` and not a hand-mixed yellow — the palette's "something
to do about it, not yet an error" tone.

## struct `Slot : View`

Mounted directly above a composer. Both desktop shells show the same
warning on the same surface (INV-NAV-1), so the wiring lives here once
rather than being restated at each mount point.
