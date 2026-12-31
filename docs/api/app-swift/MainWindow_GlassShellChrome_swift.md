# `GlassShellChrome.swift`

<small>`MainWindow/GlassShellChrome.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/GlassShellChrome.swift)</small>

## enum `GlassShell`

The shell's own numbers and state colours.

## struct `GlassPillBackground : View`

The background of a pill of shell chrome — a nav item, a segment, a toolbar toggle.

A full continuous capsule, and feedback is colour only: the shape never scales. A row of pills
that bounce under the pointer reads as a toy, and on a translucent panel a scaling capsule also
drags its own wash across the desktop behind it.

## struct `GlassIconButtonStyle : ButtonStyle`

The shell's icon button: a circular target, no fill at rest, colour-only feedback.

Every icon-only control in the main window uses this style, usually through `OmiIconButton`, so
they share one diameter ladder (22 / 28 / 32), one hover wash, and one press state.

### `makeBody(configuration: Configuration)`
