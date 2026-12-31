# `FloatingBarMotion.swift`

<small>`FloatingControlBar/FloatingBarMotion.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarMotion.swift)</small>

## enum `FloatingBarMotion`

The floating bar's named motion, in one place, until the app-wide tokens in
`Theme/OmiMotion.swift` absorb them. Every call still goes through `OmiMotion.withGated` /
`.omiAnimation`, so Reduce Motion is honored at the call site as before.

Springs the bar used before this file, and where each went:

| Was | Now |
|---|---|
| `.spring(0.24, 0.9)` ×4, `.spring(0.22, 0.9)` | `responseSurface` |
| `.spring(0.35, 0.82)` | `notice` |
| `.spring(0.28, 0.85)` | `inlineFeedback` |
| `.spring(0.18, 0.74)` | `logoHover` |
| `.spring(0.35, 0.75)` / `.spring(0.3, 1.0)` | `hoverMenuExpand` / `hoverMenuCollapse` (defined on the window, where source tests pin them) |
