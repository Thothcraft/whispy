# `OmiFontRegistration.swift`

<small>`Startup/OmiFontRegistration.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Startup/OmiFontRegistration.swift)</small>

## enum `OmiFontRegistration`

Registers the bundled display and UI faces with CoreText at launch so the design
systems resolve them by family name: Geist / Geist Mono (`Font.geist` /
`Font.geistMono`) and Open Runde (`Font.openRunde` — the glass system's display face
at and above `Font.inkDisplayThreshold`). The fonts ship in the executable target's
resource bundle (`Resources/Fonts/*.ttf` and `*.otf`), so registration must happen
here — `OmiTheme`'s own `Bundle.module` cannot see them.
