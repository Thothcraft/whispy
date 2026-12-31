# `PageGlassLane.swift`

<small>`MainWindow/PageGlassLane.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/PageGlassLane.swift)</small>

## enum `PageGlassLanePolicy`

Which destinations already carry their own glass, and therefore must not be wrapped in more.

A pure function of the route rather than a condition inside the router, so panel ownership is a
claim a hermetic test can hold. Nesting a
second `.behindWindow` surface inside a panel does not stack two materials, it takes a second copy
of the desktop and doubles the scrim — see `InkGlassBackdrop` — so a page wrapped twice reads
visibly muddier than the pages around it.

## enum `PageGlassLaneLayout`

Where a destination's panel sits and how big it is. Every value is delegated.

## struct `PageGlassLane <Content: View>: View`

A destination, on its own piece of glass.

It wraps the router's whole page switch rather than each page in turn, so there is exactly one
place that decides what a destination's surface is. A page inside it paints no background of its
own (`glassContent()`); the panel is the ground. Home and Rewind are handed their own-glass answer
by the router, while the older `DashboardPage` surfaces are handed `false` and use this panel.

## struct `PageGlassLanePanel <Content: View>: View`

The unconditional shared page panel.

Route policies belong to their router. The legacy shell uses `PageGlassLane` above to resolve its
overloaded sidebar indices; routers with their own route model use this panel directly after making
their own ownership decision. Passing a modern route through the legacy policy is how a persisted
Memory-hub destination cancelled Chat-first's decision to wrap Conversations and left the whole
page on the transparent window.

## struct `TransparentWindowStatusPanel <Content: View>: View`

A compact ground for transient states mounted directly on the transparent main window.

Apps and Rewind normally own their full page surfaces, so the shell correctly passes them through
without a shared lane. Their loading and error branches still need a surface of their own: bare
status text on this window is text painted straight on the wallpaper. Keeping that rule here
prevents each asynchronous branch from rebuilding the material, scrim, corner, and placement.
