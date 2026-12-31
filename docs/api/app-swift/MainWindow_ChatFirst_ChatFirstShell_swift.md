# `ChatFirstShell.swift`

<small>`MainWindow/ChatFirst/ChatFirstShell.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/ChatFirstShell.swift)</small>

## struct `ChatFirstShell : View`

Universal main-window shell. It shares the existing data owners with the
legacy shell but owns no second chat state, task state, or navigation index.

## enum `ChatFirstPageGlassLanePolicy`

Chat-first passes through every destination that owns search/content panels. Older single-panel
destinations receive the shared lane exactly once at the shell boundary.

## struct `ChatFirstPageGlassLane <Content: View>: View`

Applies Chat-first's glass decision without translating it through the legacy sidebar policy.

The legacy Conversations index is also the Memory-hub index. Translating `.conversations` to that
index and asking `PageGlassLane` to decide again let a persisted hub destination turn a required
panel into pass-through. This component makes the modern route policy the single authority and
hands its "shared" answer to the unconditional panel.

## enum `ChatFirstMemoryRoutePolicy`

## enum `ChatFirstModernNavigationPolicy`

Bridges the typed Chat-first routes to the four primary destinations exposed
by the modern top bar. Chat remains Home in this shell. Goals has no pill, so
no pill claims it; a daily recap lights the pill of the page that opened it.

## enum `ChatFirstMemoryFocusPolicy`
