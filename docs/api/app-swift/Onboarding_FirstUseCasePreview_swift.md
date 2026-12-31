# `FirstUseCasePreview.swift`

<small>`Onboarding/FirstUseCasePreview.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/FirstUseCasePreview.swift)</small>

## struct `FirstUseCasePreview : View`

The picture beside the chips: a sketch of the site the case opens, with the Omi bar over it
carrying the question. Drawn, not screenshotted, so it renders identically in both appearances,
weighs nothing, and cannot go stale against a site's real chrome.

Everything is an `Ink` alpha over the panel — the sketch is a diagram of *where* the ask happens,
not a brand reproduction, and a neutral sketch keeps the one dark element, the bar, the thing the
eye lands on.
