# `OverlayService.swift`

<small>`ProactiveAssistants/Services/OverlayService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/OverlayService.swift)</small>

## class `OverlayService`

### `showGlowAroundActiveWindow(colorMode: GlowColorMode = .focused)`

Show the glow effect around the currently active window
- Parameter colorMode: The color mode for the glow (focused = green, distracted = red)

### `showGlow(around frame: NSRect, colorMode: GlowColorMode, isPreview: Bool = false)`

Show the glow effect around a specific frame (used for preview)
- Parameters:
- frame: The frame to show the glow around
- colorMode: The color mode for the glow (focused = green, distracted = red)
- isPreview: If true, bypasses the settings check (for preview mode)

### `dismissOverlay()`

Dismiss the overlay windows
