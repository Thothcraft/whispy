# `ShellModalScrim.swift`

<small>`MainWindow/ShellModalScrim.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ShellModalScrim.swift)</small>

## enum `ShellModalScrimBounds : Equatable, Sendable, CaseIterable`

The surface a modal dim darkens.

Three cases because there are exactly three places a modal is mounted in this shell. It is written
into the environment by whoever owns the surface — never chosen at the call site — so the value is
a fact about where the modal is, not a judgement someone had to make.

## extension `EnvironmentValues`

## extension `View`

### `shellModalScrimBounds(_ bounds: ShellModalScrimBounds)`

Declares this subtree to be a surface of the given kind, for any modal dim inside it.

## enum `ShellModalScrimLayout`

Where the dim is painted and how dark it is. Every value is delegated or stated once.

## struct `ShellModalScrim : View`

A modal dim: an invisible barrier at the host's full size, and a painted surface that follows
the glass rather than the leftover air between panels.

Use it for every modal dim in the shell. A caller that reaches for a bare
`Color.black.opacity(…).ignoresSafeArea()` is drawing a rectangle on the wallpaper.

It takes no bounds: the enclosing surface publishes that (`\.shellModalScrimBounds`). See this
file's header for why that is not a parameter.
