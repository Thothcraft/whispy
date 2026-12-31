# `DesktopAutomationBridge+GlassTransparency.swift`

<small>`DesktopAutomationBridge+GlassTransparency.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/DesktopAutomationBridge+GlassTransparency.swift)</small>

## extension `DesktopAutomationActionRegistry`

Glass transparency automation actions: read and set the user's glass transparency without
cursor input. `set_glass_transparency` writes the same published value the Settings → General
slider binds to, so driving it exercises the production path every mounted panel follows.

### `registerGlassTransparencyActions()`
