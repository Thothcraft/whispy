# `DesktopWindowLayoutPolicy.swift`

<small>`MainWindow/DesktopWindowLayoutPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/DesktopWindowLayoutPolicy.swift)</small>

## enum `DesktopWindowLayoutPolicy`

The full desktop experience must fit on a 1024pt-wide display. Individual
rows choose compact layouts below their preferred width; this is only the
floor that keeps AppKit from restoring a window wider than the display.
